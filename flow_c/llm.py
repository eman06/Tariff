"""Language-model client for Flow C (query parsing and answer generation).

    api         Gemini 3.5 Flash-Lite through Google's OpenAI-compatible endpoint (GEMINI_API_KEY in .env); the default
    openrouter  Gemini 3.5 Flash-Lite through OpenRouter (OPENROUTER_API_KEY or OPEN_KEY_MAIN in .env)
    local       Qwen3-8B through Ollama's OpenAI-compatible endpoint

Model history: the proposal and the first runs used Gemini 2.5 Flash. In December 2026 it was retired on OpenRouter
("no provider serves this model anymore") and closed to new users on Google's API, so Flow C switched to Gemini 3.5
Flash-Lite through Google's API, the successor Google's error message names. Google's endpoint ignores `seed`, so the
three runs per condition are independent samples at temperature 0.2.

FLOW_C_BACKEND in .env overrides the default. Same pattern as flow_b/models.py: JSON output validated with
Pydantic, one retry on a schema error, then the caller's fallback. Rate limits (429) and server errors (5xx) are
retried with backoff (the wait counts in the measured latency). Replies are capped at MAX_TOKENS so a provider never
reserves the model's full output limit. Every call is appended to LOG (data/flow_c/llm_calls.jsonl; experiment.py
points smoke runs to their own file), so perf_c.json is computed from real calls, never typed in. Cost is the
provider's reported cost when it sends one (OpenRouter does), otherwise tokens x list price.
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

# USD per 1M tokens (input, output), paid-tier list prices (output includes thinking tokens); local models cost 0.
# A free-tier key is not billed, but cost is still reported at list price so runs are comparable.
PRICES = {"gemini-3.5-flash-lite": (0.30, 2.50), "google/gemini-3.5-flash-lite": (0.30, 2.50),
          "gemini-2.5-flash": (0.30, 2.50), "google/gemini-2.5-flash": (0.30, 2.50), "qwen3:8b": (0.0, 0.0)}
MAX_TOKENS = 4096                               # reply cap (answers are short JSON; thinking tokens count too)
RETRY_STATUS = (429, 500, 502, 503, 504)
RETRY_WAITS = (2, 5, 10, 20)                    # seconds between retries of a rate-limited / failed request

BACKENDS = {
    "openrouter": {"model": "google/gemini-3.5-flash-lite", "base": "https://openrouter.ai/api/v1",
                   "key_env": ("OPENROUTER_API_KEY", "OPEN_KEY_MAIN"), "where": "Gemini 3.5 Flash-Lite via OpenRouter"},
    "api": {"model": "gemini-3.5-flash-lite", "base": "https://generativelanguage.googleapis.com/v1beta/openai",
            "key_env": ("GEMINI_API_KEY",), "where": "Gemini 3.5 Flash-Lite API"},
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
DEFAULT_BACKEND = os.environ.get("FLOW_C_BACKEND", "api")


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
    http_retries: int = 0                     # 429/5xx retries inside _post
    wait_s: float = 0.0                       # seconds spent waiting between those retries (included in `seconds`)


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
            "response_format": {"type": "json_object"}, "max_tokens": MAX_TOKENS}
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
    retries, waited = 0, 0.0
    for i in range(len(RETRY_WAITS) + 1):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                out = json.loads(r.read())
            break
        except urllib.error.HTTPError as e:
            if e.code not in RETRY_STATUS or i == len(RETRY_WAITS):
                raise
            wait = RETRY_WAITS[i]
            try:
                wait = max(wait, min(60, int(e.headers.get("Retry-After") or 0)))
            except (TypeError, ValueError):
                pass
            time.sleep(wait)
            retries, waited = retries + 1, waited + wait
    usage = dict(out.get("usage", {}))
    usage["_http_retries"], usage["_wait_s"] = retries, waited      # rate-limit waits, logged apart from model time
    return out["choices"][0]["message"]["content"] or "", usage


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
    retries, waited = 0, 0.0
    err = None
    parsed: Optional[T] = None
    attempts = 0
    text = ""
    for attempts in (1, 2):
        try:
            text, usage = _post(backend, messages, temperature, seed)
            retries += usage.get("_http_retries", 0)
            waited += usage.get("_wait_s", 0.0)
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
                  valid=parsed is not None, attempts=attempts, seed=seed, error=err,
                  http_retries=retries, wait_s=round(waited, 3))
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(asdict(log)) + "\n")
    return parsed, log
