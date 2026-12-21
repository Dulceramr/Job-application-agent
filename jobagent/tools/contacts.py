"""extract_contacts: find emails and phone numbers in a posting with regex."""

import re

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

# A phone candidate: optional "+", then digits mixed with spaces, dots,
# dashes or parentheses. Letters or commas end the candidate.
PHONE_CANDIDATE_RE = re.compile(r"\+?\(?\d[\d\s().-]{8,}\d")

MIN_PHONE_DIGITS = 10  # Mexican numbers have 10 digits without country code
MAX_PHONE_DIGITS = 13  # e.g. 52 + 1 + 10 digits (old mobile format)


def _unique(items: list[str]) -> list[str]:
    """Remove duplicates but keep the original order."""
    return list(dict.fromkeys(items))


def extract_contacts(text: str) -> dict[str, list[str]]:
    emails = _unique([email.lower() for email in EMAIL_RE.findall(text)])

    phones = []
    for candidate in PHONE_CANDIDATE_RE.findall(text):
        digits = re.sub(r"\D", "", candidate)
        if MIN_PHONE_DIGITS <= len(digits) <= MAX_PHONE_DIGITS:
            phones.append(digits)

    return {"emails": emails, "phones": _unique(phones)}
