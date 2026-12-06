"""llm._post: rate limits and server errors are retried with backoff; other HTTP errors are not; replies are capped."""
import io
import json
import urllib.error

import pytest

from flow_c import llm


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def _ok():
    return _Resp(json.dumps({"choices": [{"message": {"content": '{"a": 1}'}}], "usage": {"prompt_tokens": 3}}).encode())


def _http(code):
    return urllib.error.HTTPError("u", code, "x", {}, io.BytesIO(b"{}"))


@pytest.fixture()
def fake(monkeypatch):
    calls = []
    monkeypatch.setattr(llm, "RETRY_WAITS", (0, 0, 0, 0))
    monkeypatch.setattr(llm, "_key", lambda b: "k")

    def install(*outcomes):
        seq = list(outcomes)

        def urlopen(req, timeout=0):
            calls.append(json.loads(req.data))
            o = seq.pop(0)
            if isinstance(o, Exception):
                raise o
            return o
        monkeypatch.setattr(llm.urllib.request, "urlopen", urlopen)
        return calls
    return install


def test_429_is_retried_then_succeeds(fake):
    calls = fake(_http(429), _http(503), _ok())
    text, usage = llm._post("api", [{"role": "user", "content": "q"}], 0.2, 0)
    assert text == '{"a": 1}' and usage["prompt_tokens"] == 3 and len(calls) == 3
    assert usage["_http_retries"] == 2 and usage["_wait_s"] == 0
    assert calls[0]["max_tokens"] == llm.MAX_TOKENS and "seed" not in calls[0]     # Google's endpoint rejects seed


def test_404_is_not_retried(fake):
    calls = fake(_http(404), _ok())
    with pytest.raises(urllib.error.HTTPError):
        llm._post("openrouter", [{"role": "user", "content": "q"}], 0.2, 0)
    assert len(calls) == 1 and calls[0]["seed"] == 0


def test_gives_up_after_the_last_wait(fake):
    calls = fake(*[_http(429)] * 5)
    with pytest.raises(urllib.error.HTTPError):
        llm._post("api", [{"role": "user", "content": "q"}], 0.2, None)
    assert len(calls) == len(llm.RETRY_WAITS) + 1
