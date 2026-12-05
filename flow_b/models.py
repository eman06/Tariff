"""One client for the two language models used in Flow B.

    api    Gemini 2.5 Flash through Google's OpenAI-compatible endpoint (key GEMINI_API_KEY in .env)
    local  Qwen3-8B through Ollama's OpenAI-compatible endpoint (http://localhost:11434/v1)

The models only ever return JSON that is validated with Pydantic. Every call is
logged (latency, tokens, cost) to data/flow_b/llm_calls.jsonl so perf_b.json is
computed from real calls, never typed in.

    ask(model, system, user, Schema, task="tiebreak") -> (Schema | None, CallLog)

One retry on invalid JSON, then the caller's fallback (None is returned).
"""
from __future__ import annotations

import hashlib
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
LOG = ROOT / "data" / "flow_b" / "llm_calls.jsonl"
# Valid answers are cached by (model, messages, temperature) so a re-run of an evaluation reuses the same answers
# instead of calling the model again. Cache hits are not logged as calls, so perf_b only counts real calls.
CACHE = ROOT / "data" / "flow_b" / "llm_cache.jsonl"
_CACHE: Optional[dict] = None

# USD per 1M tokens (input, output). Gemini 2.5 Flash list price, paid tier; local models cost 0.
PRICES = {"gemini-2.5-flash": (0.30, 2.50), "google/gemini-2.5-flash": (0.30, 2.50), "qwen3:8b": (0.0, 0.0)}

_API_GOOGLE = {"model": "gemini-2.5-flash", "base": "https://generativelanguage.googleapis.com/v1beta/openai",
               "key_env": ("GEMINI_API_KEY",), "where": "Gemini 2.5 Flash API"}
# Google no longer serves gemini-2.5-flash to new API keys (404 "no longer available to new users"), so the same
# model is reached through OpenRouter when an OpenRouter key is set, as Flow C does.
_API_OPENROUTER = {"model": "google/gemini-2.5-flash", "base": "https://openrouter.ai/api/v1",
                   "key_env": ("OPENROUTER_API_KEY", "OPEN_KEY_MAIN"), "where": "Gemini 2.5 Flash via OpenRouter"}

BACKENDS = {
    "api": _API_GOOGLE,
    "local": {"model": "qwen3:8b", "base": "http://localhost:11434/v1", "key_env": None,
              "where": "local Qwen3-8B (Ollama)"},
}

T = TypeVar("T", bound=BaseModel)


def _load_env() -> None:
    f = ROOT / ".env"
    if not f.exists():
        return
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*)\s*$", line)
        if m and m.group(1) not in os.environ:
            os.environ[m.group(1)] = m.group(2).strip().strip('"').strip("'")


_load_env()


def _key(cfg: dict) -> Optional[str]:
    return next((os.environ[k] for k in cfg["key_env"] or () if os.environ.get(k)), None)


if _key(_API_OPENROUTER):
    BACKENDS["api"] = _API_OPENROUTER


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
    error: Optional[str] = None


_LIVE: dict[str, bool] = {}


def available(backend: str) -> bool:
    """True only if the backend answers a real one-line request (a listed model that cannot load, or an API key
    without credit, is not available). Checked once per process."""
    if backend in _LIVE:
        return _LIVE[backend]
    cfg = BACKENDS[backend]
    ok = False
    if cfg["key_env"] and not _key(cfg):
        ok = False
    else:
        try:
            if not cfg["key_env"]:
                with urllib.request.urlopen(cfg["base"].replace("/v1", "") + "/api/tags", timeout=3) as r:
                    tags = json.loads(r.read())
                if not any(m.get("name", "").startswith(cfg["model"]) for m in tags.get("models", [])):
                    raise RuntimeError("model not pulled")
            _post(backend, [{"role": "user", "content": 'Reply with {"ok": true}'}], 0.0)
            ok = True
        except Exception as e:
            print(f"backend {backend} not available: {str(e)[:120]}")
    _LIVE[backend] = ok
    return ok


def _post(backend: str, messages: list[dict], temperature: float) -> tuple[str, dict]:
    cfg = BACKENDS[backend]
    body = {"model": cfg["model"], "messages": messages, "temperature": temperature,
            "response_format": {"type": "json_object"}}
    if backend == "local":
        body["reasoning_effort"] = "none"     # Qwen3: skip the thinking block, we only want JSON
    headers = {"Content-Type": "application/json"}
    if cfg["key_env"]:
        headers["Authorization"] = f"Bearer {_key(cfg)}"
    req = urllib.request.Request(cfg["base"] + "/chat/completions", data=json.dumps(body).encode(), headers=headers)
    with urllib.request.urlopen(req, timeout=180) as r:
        out = json.loads(r.read())
    return out["choices"][0]["message"]["content"] or "", out.get("usage", {})


def _extract_json(text: str) -> str:
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()
    m = re.search(r"\{.*\}", text, flags=re.S)
    return m.group(0) if m else text


def _cache() -> dict:
    global _CACHE
    if _CACHE is None:
        _CACHE = {}
        if CACHE.exists():
            for line in CACHE.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    d = json.loads(line)
                    _CACHE[d["key"]] = d["text"]
    return _CACHE


def _cache_key(model: str, messages: list[dict], temperature: float) -> str:
    raw = json.dumps({"m": model, "msg": messages, "t": temperature}, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def ask(backend: str, system: str, user: str, schema: type[T], task: str,
        temperature: float = 0.0) -> tuple[Optional[T], CallLog]:
    cfg = BACKENDS[backend]
    messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    key = _cache_key(cfg["model"], messages, temperature)
    if os.environ.get("FLOW_B_NO_CACHE") != "1" and key in _cache():
        try:
            hit = schema.model_validate_json(_extract_json(_cache()[key]))
            return hit, CallLog(task=task, backend=backend, model=cfg["model"], seconds=0.0, prompt_tokens=0,
                                completion_tokens=0, cost_usd=0.0, valid=True, attempts=0, error=None)
        except ValidationError:
            pass
    t0 = time.perf_counter()
    pt = ct = 0
    err = None
    parsed: Optional[T] = None
    attempts = 0
    for attempts in (1, 2):                    # one retry, then fallback
        try:
            text, usage = _post(backend, messages, temperature)
            pt += usage.get("prompt_tokens", 0)
            ct += usage.get("completion_tokens", 0)
            parsed = schema.model_validate_json(_extract_json(text))
            err = None
            _cache()[key] = text
            CACHE.parent.mkdir(parents=True, exist_ok=True)
            with CACHE.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"key": key, "task": task, "model": cfg["model"], "text": text}) + "\n")
            break
        except ValidationError as e:
            err = f"schema: {e.errors()[0]['msg']}"
            messages = messages + [{"role": "assistant", "content": text},
                                   {"role": "user", "content": "That was not valid. Reply with JSON only, matching the schema."}]
        except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError) as e:
            err = f"transport: {e!r}"[:200]
    pin, pout = PRICES.get(cfg["model"], (0.0, 0.0))
    log = CallLog(task=task, backend=backend, model=cfg["model"], seconds=round(time.perf_counter() - t0, 3),
                  prompt_tokens=pt, completion_tokens=ct, cost_usd=(pt * pin + ct * pout) / 1e6,
                  valid=parsed is not None, attempts=attempts, error=err)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(asdict(log)) + "\n")
    return parsed, log
