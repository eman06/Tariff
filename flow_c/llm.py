"""Language-model client for Flow C (query parsing and answer generation).

    openrouter  Gemini 2.5 Flash through OpenRouter (OPENROUTER_API_KEY or OPEN_KEY_MAIN in .env); the default
    api         Gemini 2.5 Flash through Google's OpenAI-compatible endpoint (GEMINI_API_KEY in .env)
    local       Qwen3-8B through Ollama's OpenAI-compatible endpoint

FLOW_C_BACKEND in .env overrides the default. Same pattern as flow_b/models.py: JSON output validated with
Pydantic, one retry, then the caller's fallback. Every call is appended to data/flow_c/llm_calls.jsonl, so
perf_c.json is computed from real calls, never typed in. Cost is the provider's reported cost when it sends
one (OpenRouter does), otherwise tokens x list price.
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional, TypeVar

from pydantic import BaseModel, ValidationError

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "data" / "flow_c" / "llm_calls.jsonl"

# USD per 1M tokens (input, output): Gemini 2.5 Flash list price, paid tier; local models cost 0.
PRICES = {"gemini-2.5-flash": (0.30, 2.50), "google/gemini-2.5-flash": (0.30, 2.50), "qwen3:8b": (0.0, 0.0)}

BACKENDS = {
    "openrouter": {"model": "google/gemini-2.5-flash", "base": "https://openrouter.ai/api/v1",
                   "key_env": ("OPENROUTER_API_KEY", "OPEN_KEY_MAIN"), "where": "Gemini 2.5 Flash via OpenRouter"},
    "api": {"model": "gemini-2.5-flash", "base": "https://generativelanguage.googleapis.com/v1beta/openai",
            "key_env": ("GEMINI_API_KEY",), "where": "Gemini 2.5 Flash API"},
    "local": {"model": "qwen3:8b", "base": os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/v1"),
              "key_env": (), "where": "local Qwen3-8B (Ollama)"},
}

T = TypeVar("T", bound=BaseModel)


def _load_env() -> None:
    f = ROOT / ".env"
    if not f.exists():
        return
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*?)\s*(#.*)?$", line)
        if m and m.group(2) and m.group(1) not in os.environ:
            os.environ[m.group(1)] = m.group(2).strip('"').strip("'")


_load_env()
DEFAULT_BACKEND = os.environ.get("FLOW_C_BACKEND", "openrouter")


def _key(backend: str) -> Optional[str]:
    return next((os.environ[k] for k in BACKENDS[backend]["key_env"] if os.environ.get(k)), None)


@dataclass
class CallLog:
    task: str
    backend: str
    model: str
    seconds: float
    prompt_tokens: int
    completion_tokens: int
    cost_usd: float
    valid: bool
    attempts: int
    seed: Optional[int] = None
    error: Optional[str] = None


def available(backend: str) -> bool:
    cfg = BACKENDS[backend]
    if cfg["key_env"]:
        return _key(backend) is not None
    try:
        with urllib.request.urlopen(cfg["base"].replace("/v1", "") + "/api/tags", timeout=3) as r:
            tags = json.loads(r.read())
        return any(m.get("name", "").startswith(cfg["model"]) for m in tags.get("models", []))
    except Exception:
        return False


def _post(backend: str, messages: list[dict], temperature: float, seed: Optional[int]) -> tuple[str, dict]:
    cfg = BACKENDS[backend]
    body = {"model": cfg["model"], "messages": messages, "temperature": temperature,
            "response_format": {"type": "json_object"}}
    if backend == "local":
        body["reasoning_effort"] = "none"
    # Google's own OpenAI-compatible endpoint rejects "seed" (400), so `api` runs are independent samples at
    # the given temperature; the seed is still logged to tell the runs apart.
    if seed is not None and backend != "api":
        body["seed"] = seed
    headers = {"Content-Type": "application/json"}
    if cfg["key_env"]:
        headers["Authorization"] = f"Bearer {_key(backend)}"
    req = urllib.request.Request(cfg["base"] + "/chat/completions", data=json.dumps(body).encode(), headers=headers)
    with urllib.request.urlopen(req, timeout=120) as r:
        out = json.loads(r.read())
    return out["choices"][0]["message"]["content"] or "", out.get("usage", {})


def _extract_json(text: str) -> str:
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()
    m = re.search(r"\{.*\}", text, flags=re.S)
    return m.group(0) if m else text


def ask(backend: str, system: str, user: str, schema: type[T], task: str,
        temperature: float = 0.0, seed: Optional[int] = None) -> tuple[Optional[T], CallLog]:
    cfg = BACKENDS[backend]
    messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    t0 = time.perf_counter()
    pt = ct = 0
    reported: Optional[float] = None
    err = None
    parsed: Optional[T] = None
    attempts = 0
    text = ""
    for attempts in (1, 2):
        try:
            text, usage = _post(backend, messages, temperature, seed)
            pt += usage.get("prompt_tokens", 0)
            ct += usage.get("completion_tokens", 0)
            if usage.get("cost") is not None:
                reported = (reported or 0.0) + usage["cost"]
            parsed = schema.model_validate_json(_extract_json(text))
            err = None
            break
        except ValidationError as e:
            err = f"schema: {e.errors()[0]['msg']}"
            messages = messages + [{"role": "assistant", "content": text},
                                   {"role": "user", "content": "That was not valid. Reply with JSON only, matching the schema."}]
        except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError) as e:
            err = f"transport: {e!r}"[:200]
    pin, pout = PRICES.get(cfg["model"], (0.0, 0.0))
    cost = reported if reported is not None else (pt * pin + ct * pout) / 1e6
    log = CallLog(task=task, backend=backend, model=cfg["model"], seconds=round(time.perf_counter() - t0, 3),
                  prompt_tokens=pt, completion_tokens=ct, cost_usd=cost,
                  valid=parsed is not None, attempts=attempts, seed=seed, error=err)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(asdict(log)) + "\n")
    return parsed, log
