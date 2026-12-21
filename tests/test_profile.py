import json
from pathlib import Path

import pytest

from jobagent.errors import ToolError
from jobagent.tools.profile import get_profile

EXAMPLE_PROFILE = Path(__file__).parent.parent / "profile.example.json"


def write_json(path, data):
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def test_loads_the_example_profile():
    profile = get_profile(EXAMPLE_PROFILE)
    assert profile["name"] == "Ana Example"
    assert "Python" in profile["skills"]


def test_missing_file_is_an_error_that_explains_what_to_do(tmp_path):
    with pytest.raises(ToolError, match="profile.example.json"):
        get_profile(tmp_path / "profile.json")


def test_invalid_json_is_an_error(tmp_path):
    path = tmp_path / "profile.json"
    path.write_text("{ not json", encoding="utf-8")
    with pytest.raises(ToolError, match="not valid JSON"):
        get_profile(path)


@pytest.mark.parametrize("bad_skills", [None, "Python", [], ["Python", 3]])
def test_skills_must_be_a_non_empty_list_of_strings(tmp_path, bad_skills):
    data = {"name": "X"} if bad_skills is None else {"name": "X", "skills": bad_skills}
    path = write_json(tmp_path / "profile.json", data)
    with pytest.raises(ToolError, match="skills"):
        get_profile(path)
