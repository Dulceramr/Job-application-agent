"""get_profile: load the candidate's real data from profile.json.

This file is the single source of truth: the agent may only use facts
found here, never invent skills or experience.
"""

import json
from pathlib import Path
from typing import Any

from jobagent.errors import ToolError


def get_profile(path: Path | str = "profile.json") -> dict[str, Any]:
    path = Path(path)
    if not path.exists():
        raise ToolError(
            f"Profile not found at {path}. Copy profile.example.json to profile.json and edit it."
        )

    try:
        profile = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ToolError(f"{path} is not valid JSON: {exc}") from exc

    skills = profile.get("skills") if isinstance(profile, dict) else None
    if not (
        isinstance(skills, list)
        and skills
        and all(isinstance(skill, str) for skill in skills)
    ):
        raise ToolError(f"{path}: 'skills' must be a non-empty list of strings.")

    return profile
