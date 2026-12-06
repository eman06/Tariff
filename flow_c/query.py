"""Question parser: a customer's question -> ParsedQuery slots (service, customer type, account type, the raw
time expression, bank family).

    parse_llm    the language model fills the slots using the versioned prompt prompts/query_v2.txt, whose
                 few-shot examples are taken only from questions/parser_dev.json. It copies the time expression
                 word for word and never sees or produces a date.
    parse_regex  baseline without a model: bank keyword -> family, keyword lists for customer and account type,
                 a regular expression that cuts out the time phrase, and the remaining words minus stopwords as
                 the service.

For both methods the time expression is turned into an interval afterwards by flow_c.dates, in code.
"""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from flow_c import llm
from flow_c.contracts import ParsedQuery
from flow_c.dates import MONTHS

PROMPT_VERSION = "query_v2"                      # v2 (Dec 2026): keeps before/after/since/from in the time phrase
PROMPT = Path(__file__).resolve().parent / "prompts" / f"{PROMPT_VERSION}.txt"

FAMILY_PATTERNS = {
    "meezan_soc": r"\bmeezan(?:\s+bank)?",
    "alfalah_soc": r"\b(?:bank\s+)?alfalah",
    "nbp_soc": r"\bnational\s+bank\s+of\s+pakistan|\bnbp\b",
    "bop_soc": r"\b(?:the\s+)?bank\s+of\s+(?:the\s+)?punjab|\bbop\b",
}
CUSTOMER_PATTERNS = {
    "senior citizen": r"\bsenior\s+citizens?",
    "non-resident": r"\bnon[- ]?residents?",
    "corporate": r"\bcorporate(?:\s+(?:customers?|clients?))?",
    "sme": r"\bsmes?\b",
    "student": r"\bstudents?\b",
    "freelancer": r"\bfreelancers?\b",
    "individual": r"\bindividual(?:\s+(?:customers?|clients?))?",
}
ACCOUNT_PATTERNS = {
    "roshan digital": r"\broshan\s+digital(?:\s+accounts?)?",
    "asaan": r"\basaan(?:\s+accounts?)?",
    "basic banking": r"\bbasic\s+banking(?:\s+accounts?)?",
    "foreign currency": r"\bforeign\s+currency\s+accounts?",
    "current": r"\bcurrent\s+accounts?",
    "savings": r"\bsavings?\s+accounts?",
}

_M = "(?:" + "|".join(sorted(MONTHS, key=len, reverse=True)) + r")\.?"
_M_BARE = "(?:" + "|".join(sorted((m for m in MONTHS if m != "may"), key=len, reverse=True)) + ")"
_Y = r"(?:19|20)\d{2}"
_N = r"(?:\d{1,3}|a|an|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)"
_U = r"(?:days?|weeks?|months?|quarters?|half[- ]?years?|half|years?)"
_SEP = r"\s*(?:[-–—]|to|and|until|till)\s*"
_ATOM = "|".join([
    rf"(?:{_M}\s+)?{_Y}\s+(?:change|revision|amendment|update)s?",
    rf"(?:change|revision|amendment|update)s?\s+in\s+(?:{_M}\s+)?{_Y}",
    r"\d{4}-\d{1,2}-\d{1,2}",
    r"\d{1,2}[./-]\d{1,2}[./-](?:\d{4}|\d{2})",
    rf"\d{{1,2}}(?:st|nd|rd|th)?\s+(?:of\s+)?{_M}(?:,?\s+{_Y})?",
    rf"{_M}\s+\d{{1,2}}(?:st|nd|rd|th)?,?\s+{_Y}",
    rf"(?:{_M}{_SEP})?{_M},?\s+(?:of\s+)?{_Y}",
    rf"(?:first|second|1st|2nd|third|3rd|fourth|4th|latter|last)\s+(?:half|quarter)(?:[- ]year)?(?:\s+of)?\s+(?:{_Y}|this\s+year|last\s+year)",
    r"(?:first|second|1st|2nd|latter)\s+half(?:[- ]year)?",
    rf"h[12]\s+{_Y}|{_Y}\s+h[12]|q[1-4]\s+{_Y}|{_Y}\s+q[1-4]",
    r"(?:fy|fiscal\s+year)\s?\d{2,4}(?:-\d{2,4})?",
    rf"(?:last|past|previous|prior|this|current|next)\s+(?:{_N}\s+)?{_U}(?:\s+so\s+far)?",
    r"earlier\s+this\s+year|so\s+far\s+this\s+year",
    rf"{_N}\s+{_U}\s+ago",
    rf"(?:last|previous|past)\s+{_M_BARE}",
    rf"{_M_BARE}\s+(?:last|this)\s+year",
    _Y,
    _M_BARE,
    r"today|yesterday|right\s+now|now|currently|these\s+days|at\s+present|nowadays|current",
])
TIME_RE = re.compile(
    rf"\b(?:(?:before|prior\s+to|after|since|from|between|as\s+of|as\s+on)\s+)?(?:the\s+)?"
    rf"(?:(?:start|beginning|end)\s+of\s+)?(?:{_ATOM})(?:{_SEP}(?:{_ATOM}))?\b", re.I)

STOPWORDS = set("""
what whats what's was is are were did does do how much many the a an for of at in on to by from with will would
be been has have had my i me it its get go went up down different higher lower change changed charge charged
charges charging fee fees cost costs price prices rate rates bank s customers clients than if over during since
before after as there any please tell
""".split())


def parse_llm(question: str, today: date, backend: str = llm.DEFAULT_BACKEND) -> tuple[ParsedQuery | None, llm.CallLog]:
    # `today` is deliberately not sent: the model only copies the time phrase, dates.resolve does the rest.
    system = PROMPT.read_text(encoding="utf-8")
    return llm.ask(backend, system, f"Question: {question}", ParsedQuery, task=f"parse:{PROMPT_VERSION}")


def _take(text: str, patterns: dict[str, str]) -> tuple[str | None, str]:
    """First label whose pattern occurs in text, and the text with that occurrence blanked out."""
    for label, pat in patterns.items():
        if m := re.search(pat, text, re.I):
            return label, text[:m.start()] + " " + text[m.end():]
    return None, text


def parse_regex(question: str, today: date) -> ParsedQuery:
    text = question
    family, text = _take(text, FAMILY_PATTERNS)
    customer, text = _take(text, CUSTOMER_PATTERNS)
    account, text = _take(text, ACCOUNT_PATTERNS)
    spans = list(TIME_RE.finditer(text))
    time_expression = None
    if spans:
        m = max(spans, key=lambda s: len(s.group(0)))
        time_expression = m.group(0).strip()
        text = text[:m.start()] + " " + text[m.end():]
    words = [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS]
    return ParsedQuery(service=" ".join(words), customer_type=customer, account_type=account,
                       time_expression=time_expression, family=family)
