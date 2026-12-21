from datetime import datetime

import pytest

from jobagent.errors import ToolError
from jobagent.tools.email import draft_email

NOW = datetime(2026, 12, 21, 9, 30, 0)


def test_saves_draft_with_headers_and_body(tmp_path):
    result = draft_email(
        to="jobs@acme.com",
        subject="Application: Python Developer",
        body="Hello,\n\nI am applying for the role.",
        drafts_dir=tmp_path,
        now=NOW,
    )

    path = tmp_path / "email_20261221-093000_application-python-developer.txt"
    assert result == {"path": str(path)}
    assert path.read_text(encoding="utf-8") == (
        "To: jobs@acme.com\n"
        "Subject: Application: Python Developer\n"
        "\n"
        "Hello,\n\nI am applying for the role.\n"
    )


def test_creates_the_drafts_folder_if_missing(tmp_path):
    drafts_dir = tmp_path / "drafts"
    draft_email("a@b.com", "Hi", "Body", drafts_dir=drafts_dir, now=NOW)
    assert drafts_dir.is_dir()


def test_never_overwrites_an_existing_draft(tmp_path):
    first = draft_email("a@b.com", "Hi", "One", drafts_dir=tmp_path, now=NOW)
    second = draft_email("a@b.com", "Hi", "Two", drafts_dir=tmp_path, now=NOW)

    assert first["path"] != second["path"]
    assert second["path"].endswith("_2.txt")


@pytest.mark.parametrize(
    "to, subject, body, problem",
    [
        ("not-an-email", "Hi", "Body", "email address"),
        ("a@b.com", "  ", "Body", "subject"),
        ("a@b.com", "Hi", "", "body"),
        ("a@b.com", "Hi\nBcc: x@evil.com", "Body", "subject"),
    ],
)
def test_invalid_input_is_an_error(tmp_path, to, subject, body, problem):
    with pytest.raises(ToolError, match=problem):
        draft_email(to, subject, body, drafts_dir=tmp_path, now=NOW)
