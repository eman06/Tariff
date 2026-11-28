"""Hybrid retrieval over cell-rows: BM25 + dense, fused with reciprocal rank fusion (k = 60).

    r = Retriever(build_cells("gold"))
    hits = r.search("pay order charges for non-customers", k=5, allowed_docs=["meezan_2025h2"])

Lexical: rank_bm25.BM25Okapi when installed, else the built-in Okapi BM25 below (k1 = 1.5, b = 0.75,
idf = ln(1 + (N - df + 0.5) / (df + 0.5))), so CI needs no extra package.
Dense: BAAI/bge-m3 through sentence-transformers when the package is installed and the model is
already in the local cache (never downloaded here); otherwise cosine similarity of character 3-gram
TF-IDF vectors (sublinear tf, smoothed idf), a lexical stand-in that also matches partial words and
spelling variants but has no semantics. `bm25_backend` and `dense_backend` record which ones ran, so
results state it.

`allowed_docs` is a hard filter: only cells of those documents (the versions valid for the question's
interval, from flow_c.validity) can be returned. None means no filter.
"""
from __future__ import annotations

import math
import re
from collections import Counter, defaultdict
from typing import Iterable, Optional

from flow_c.contracts import CellDoc, Hit

RRF_K = 60
BGE_M3 = "BAAI/bge-m3"
TOKEN = re.compile(r"\w+(?:[.,]\d+)*")


def tokenize(text: str) -> list[str]:
    return TOKEN.findall(text.lower())


def char_ngrams(text: str, n: int = 3) -> Counter:
    t = f" {' '.join(text.lower().split())} "
    return Counter(t[i:i + n] for i in range(max(len(t) - n + 1, 0)))


class _BM25:
    """Okapi BM25 with an inverted index; scores only the documents that share a query term."""

    def __init__(self, docs: list[list[str]], k1: float = 1.5, b: float = 0.75):
        self.k1, self.b = k1, b
        self.tf = [Counter(d) for d in docs]
        self.len = [len(d) for d in docs]
        self.avg = (sum(self.len) / len(docs)) if docs else 0.0
        self.post: dict[str, list[int]] = defaultdict(list)
        for i, c in enumerate(self.tf):
            for term in c:
                self.post[term].append(i)
        n = len(docs)
        self.idf = {t: math.log(1 + (n - len(p) + 0.5) / (len(p) + 0.5)) for t, p in self.post.items()}

    def get_scores(self, query: list[str]) -> list[float]:
        scores = [0.0] * len(self.tf)
        for term in set(query):
            for i in self.post.get(term, ()):
                f = self.tf[i][term]
                norm = self.k1 * (1 - self.b + self.b * self.len[i] / self.avg) if self.avg else self.k1
                scores[i] += self.idf[term] * f * (self.k1 + 1) / (f + norm)
        return scores


class _CharTfidf:
    """Cosine similarity of L2-normalised character 3-gram TF-IDF vectors."""

    def __init__(self, texts: list[str]):
        grams = [char_ngrams(t) for t in texts]
        df = Counter(g for c in grams for g in c)
        n = len(texts)
        self.idf = {g: math.log((1 + n) / (1 + d)) + 1 for g, d in df.items()}
        self.post: dict[str, list[tuple[int, float]]] = defaultdict(list)
        self.n = n
        for i, c in enumerate(grams):
            vec = self._weights(c)
            for g, w in vec.items():
                self.post[g].append((i, w))

    def _weights(self, counts: Counter) -> dict[str, float]:
        vec = {g: (1 + math.log(f)) * self.idf[g] for g, f in counts.items() if g in self.idf}
        norm = math.sqrt(sum(w * w for w in vec.values())) or 1.0
        return {g: w / norm for g, w in vec.items()}

    def get_scores(self, query: str) -> list[float]:
        scores = [0.0] * self.n
        for g, qw in self._weights(char_ngrams(query)).items():
            for i, w in self.post.get(g, ()):
                scores[i] += qw * w
        return scores


def _load_bge_m3():
    """The cached BGE-M3 model, or None when sentence-transformers or the cached weights are missing."""
    try:
        from sentence_transformers import SentenceTransformer
        return SentenceTransformer(BGE_M3, local_files_only=True)
    except Exception:   # not installed, not cached, or no torch: fall back to char 3-gram TF-IDF
        return None


class Retriever:
    """Index a list of CellDoc once; search with BM25, dense, or both fused (RRF)."""

    def __init__(self, cells: list[CellDoc], dense: str = "auto"):
        """dense: "auto" (BGE-M3 if cached, else char 3-gram TF-IDF), "bge-m3", or "tfidf"."""
        self.cells = cells
        self.texts = [c.text() for c in cells]
        docs = [tokenize(t) for t in self.texts]
        try:
            from rank_bm25 import BM25Okapi
        except ImportError:
            BM25Okapi = None
        if BM25Okapi is not None and docs:      # rank_bm25 divides by the corpus size
            self._bm25, self.bm25_backend = BM25Okapi(docs), "rank_bm25"
        else:
            self._bm25, self.bm25_backend = _BM25(docs), "builtin"
        self._dense_choice = dense
        self._dense = None
        self.dense_backend: Optional[str] = None     # set when the dense index is first built

    def _dense_scores(self, text: str) -> list[float]:
        if self._dense is None:
            model = _load_bge_m3() if self._dense_choice in ("auto", "bge-m3") else None
            if model is None and self._dense_choice == "bge-m3":
                raise RuntimeError(f"{BGE_M3} is not available locally (install sentence-transformers and cache the model)")
            if model is not None:
                emb = model.encode(self.texts, normalize_embeddings=True, batch_size=32)
                self._dense, self.dense_backend = (model, emb), "bge-m3"
            else:
                self._dense, self.dense_backend = _CharTfidf(self.texts), "char3-tfidf"
        if self.dense_backend == "bge-m3":
            model, emb = self._dense
            q = model.encode([text], normalize_embeddings=True)[0]
            return [float(x) for x in emb @ q]
        return self._dense.get_scores(text)

    @staticmethod
    def _ranked(scores: list[float], keep: set[int] | None) -> list[int]:
        idx = [i for i, s in enumerate(scores) if s > 0 and (keep is None or i in keep)]
        return sorted(idx, key=lambda i: (-scores[i], i))

    def search(self, text: str, k: int = 5, allowed_docs: Optional[Iterable[str]] = None,
               mode: str = "hybrid") -> list[Hit]:
        """Top-k cells for `text`, restricted to `allowed_docs` when given."""
        if mode not in ("bm25", "dense", "hybrid"):
            raise ValueError(f"unknown mode {mode!r} (bm25 | dense | hybrid)")
        keep = None
        if allowed_docs is not None:
            allowed = set(allowed_docs)
            keep = {i for i, c in enumerate(self.cells) if c.doc_id in allowed}
        if not self.cells or keep == set():
            return []
        lists: list[tuple[list[int], list[float]]] = []
        if mode in ("bm25", "hybrid"):
            s = [float(x) for x in self._bm25.get_scores(tokenize(text))]
            lists.append((self._ranked(s, keep), s))
        if mode in ("dense", "hybrid"):
            s = self._dense_scores(text)
            lists.append((self._ranked(s, keep), s))
        if mode != "hybrid":
            order, s = lists[0]
            return [Hit(cell=self.cells[i], score=s[i], rank=r + 1) for r, i in enumerate(order[:k])]
        fused: dict[int, float] = defaultdict(float)
        for order, _ in lists:
            for r, i in enumerate(order):
                fused[i] += 1.0 / (RRF_K + r + 1)
        order = sorted(fused, key=lambda i: (-fused[i], i))
        return [Hit(cell=self.cells[i], score=fused[i], rank=r + 1) for r, i in enumerate(order[:k])]
