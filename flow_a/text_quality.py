"""Decide per page whether the PDF text layer can be trusted.

Pages whose text layer is empty (scanned) or noisy OCR are routed to the
vision-language fallback. Thresholds are starting values (proposal, A4/A14)
and are reported in e1.json so they can be tuned on the development split.
"""
from __future__ import annotations

import re

import pymupdf

from common.schema import PageInfo

BAD_CHAR_MAX = 0.01        # > 1 % replacement / private-use chars
GIBBERISH_MAX = 0.20       # > 20 % of alphabetic tokens look like non-words
DUP_LINES_MAX = 0.30       # reported only: repeated values are normal in fee tables
SCAN_COVERAGE_MIN = 0.80   # page is mostly one raster image -> text layer is OCR of a scan
MIN_CHARS = 40

_TOKEN = re.compile(r"[A-Za-z]{3,}")
_VOWEL = re.compile(r"[aeiouyAEIOUY]")


def _bad_char_ratio(text: str) -> float:
    if not text:
        return 0.0
    bad = sum(1 for ch in text if ch == "�" or 0xE000 <= ord(ch) <= 0xF8FF
              or (ord(ch) < 32 and ch not in "\n\t\r"))
    return bad / len(text)


def _gibberish_ratio(text: str) -> float:
    toks = _TOKEN.findall(text)
    if not toks:
        return 0.0
    def odd(t: str) -> bool:
        if not _VOWEL.search(t):
            return True
        # mixed case inside a word ("rERy", "ICN") or 4+ consonants in a row
        if re.search(r"[a-z][A-Z]", t) or re.search(r"[^aeiouyAEIOUY\W\d]{5,}", t):
            return True
        return False
    return sum(odd(t) for t in toks) / len(toks)


def _dup_ratio(text: str) -> float:
    lines = [l.strip() for l in text.splitlines() if len(l.strip()) > 8]
    if not lines:
        return 0.0
    return 1 - len(set(lines)) / len(lines)


def _image_coverage(page: pymupdf.Page) -> float:
    area = abs(page.rect)
    if not area:
        return 0.0
    cover = 0.0
    for info in page.get_image_info():
        r = pymupdf.Rect(info["bbox"]) & page.rect
        cover = max(cover, abs(r) / area)   # largest single image; overlaps not double-counted
    return cover


def page_info(page: pymupdf.Page) -> PageInfo:
    text = page.get_text()
    n_img = len(page.get_images(full=True))
    bad, gib, dup = _bad_char_ratio(text), _gibberish_ratio(text), _dup_ratio(text)
    cov = _image_coverage(page)
    if len(text.strip()) < MIN_CHARS:
        layer = "empty"
    elif bad > BAD_CHAR_MAX or gib > GIBBERISH_MAX:
        layer = "ocr_noisy"
    elif cov >= SCAN_COVERAGE_MIN:
        layer = "scanned_ocr"
    else:
        layer = "ok"
    needs_vlm = layer != "ok" and (n_img > 0 or layer != "empty")
    return PageInfo(page=page.number + 1, n_chars=len(text), n_images=n_img,
                    bad_char_ratio=round(bad, 4), gibberish_ratio=round(gib, 4),
                    duplicate_line_ratio=round(dup, 4), image_coverage=round(cov, 3), text_layer=layer, needs_vlm=needs_vlm)


THRESHOLDS = dict(bad_char_max=BAD_CHAR_MAX, gibberish_max=GIBBERISH_MAX,
                  scan_coverage_min=SCAN_COVERAGE_MIN, min_chars=MIN_CHARS)
