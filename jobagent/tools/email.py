"""draft_email: save an email draft to a text file. It never sends anything."""

import re
from datetime import datetime
from pathlib import Path

from jobagent.errors import ToolError
from jobagent.tools.contacts import EMAIL_RE


def _slugify(text: str, max_length: int = 40) -> str:
    """'Application: Python Dev!' -> 'application-python-dev'"""
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:max_length].rstrip("-") or "draft"


def _validate(to: str, subject: str, body: str) -> None:
    if not EMAIL_RE.fullmatch(to.strip()):
        raise ToolError(f"Invalid email address: {to!r}")
    if not subject.strip():
        raise ToolError("The email subject is empty.")
    if "\n" in subject or "\r" in subject:
        # A newline in a header could inject extra headers (e.g. "Bcc:").
        raise ToolError("The email subject must be a single line.")
    if not body.strip():
        raise ToolError("The email body is empty.")


def draft_email(
    to: str,
    subject: str,
    body: str,
    drafts_dir: Path | str = "drafts",
    now: datetime | None = None,
) -> dict[str, str]:
    _validate(to, subject, body)
    now = now or datetime.now()
    drafts_dir = Path(drafts_dir)
    drafts_dir.mkdir(parents=True, exist_ok=True)

    stem = f"email_{now:%Y%m%d-%H%M%S}_{_slugify(subject)}"
    path = drafts_dir / f"{stem}.txt"
    counter = 2
    while path.exists():
        path = drafts_dir / f"{stem}_{counter}.txt"
        counter += 1

    content = f"To: {to.strip()}\nSubject: {subject.strip()}\n\n{body.strip()}\n"
    path.write_text(content, encoding="utf-8")
    return {"path": str(path)}
