"""Sentence embeddings for row labels.

Uses a small sentence-transformer (BAAI/bge-small-en-v1.5) when the package is installed,
otherwise (or with FLOW_B_EMBED=tfidf) a character 3-gram TF-IDF vector (deterministic, no download). The backend that
was used is recorded in every alignment output so results can be reproduced.
"""
from __future__ import annotations

import math
import os
import re
from collections import Counter
from functools import lru_cache

import numpy as np

MODEL = "BAAI/bge-small-en-v1.5"


@lru_cache(maxsize=1)
def _st():
    if os.environ.get("FLOW_B_EMBED") == "tfidf":   # force the fallback (CI, reproducibility checks)
        return None
    try:
        from sentence_transformers import SentenceTransformer
        return SentenceTransformer(MODEL, device="cpu")
    except Exception:
        return None


def backend() -> str:
    return MODEL if _st() is not None else "char3-tfidf"


def _grams(s: str) -> Counter:
    s = " " + re.sub(r"\s+", " ", s.lower()) + " "
    return Counter(s[i:i + 3] for i in range(len(s) - 2))


def encode(texts: list[str]) -> np.ndarray:
    """Unit-length vectors, one per text."""
    if not texts:
        return np.zeros((0, 1))
    m = _st()
    if m is not None:
        return np.asarray(m.encode(texts, batch_size=64, normalize_embeddings=True, show_progress_bar=False))
    grams = [_grams(t) for t in texts]
    df = Counter(g for c in grams for g in c)
    vocab = {g: i for i, g in enumerate(df)}
    n = len(texts)
    X = np.zeros((n, len(vocab)), dtype=np.float32)
    for r, c in enumerate(grams):
        for g, tf in c.items():
            X[r, vocab[g]] = (1 + math.log(tf)) * math.log((1 + n) / (1 + df[g]) + 1)
    X /= np.linalg.norm(X, axis=1, keepdims=True) + 1e-9
    return X


def cosine_matrix(a: list[str], b: list[str]) -> np.ndarray:
    """Cosine similarity between every text in a and every text in b, clipped to [0, 1]."""
    if not a or not b:
        return np.zeros((len(a), len(b)))
    if _st() is None:                      # shared vocabulary for TF-IDF
        X = encode(a + b)
        A, B = X[:len(a)], X[len(a):]
    else:
        A, B = encode(a), encode(b)
    return np.clip(A @ B.T, 0.0, 1.0)
