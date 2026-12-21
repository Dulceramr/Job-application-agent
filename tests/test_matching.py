from jobagent.tools.matching import match_score


def test_score_matched_and_gaps():
    posting = "We need Python, SQL and Docker experience."
    result = match_score(posting, skills=["Python", "SQL", "pandas"])

    assert result == {
        "score": 67,
        "detected": ["docker", "python", "sql"],
        "matched": ["python", "sql"],
        "gaps": ["docker"],
    }


def test_matching_ignores_case_and_understands_aliases():
    posting = "Experience with JS and Postgres is a plus."
    result = match_score(posting, skills=["JavaScript", "PostgreSQL"])

    assert result["matched"] == ["javascript", "postgresql"]
    assert result["score"] == 100


def test_matches_whole_words_only():
    # "Java" must not be found inside "JavaScript"
    result = match_score("We love JavaScript.", skills=["Java"])

    assert result["detected"] == ["javascript"]
    assert result["matched"] == []
    assert result["score"] == 0


def test_profile_skills_outside_the_vocabulary_still_count():
    posting = "Background in scientific computing required."
    result = match_score(posting, skills=["scientific computing"])

    assert result["matched"] == ["scientific computing"]


def test_skills_with_symbols_are_detected():
    result = match_score("Stack: C++, C# and Node.js", skills=["C#"])

    assert result["detected"] == ["c#", "c++", "node.js"]
    assert result["matched"] == ["c#"]


def test_no_known_skills_in_posting_gives_unclear_score():
    result = match_score("Join our amazing team! Great vibes.", skills=["Python"])

    assert result["score"] is None
    assert result["detected"] == []


def test_common_english_words_are_not_skills():
    posting = "You will excel at teamwork and help the rest of the team."
    result = match_score(posting, skills=["Python"])

    assert result["detected"] == []
