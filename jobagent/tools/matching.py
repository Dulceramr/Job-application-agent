"""match_score: deterministic comparison of a posting with the profile skills.

No AI here on purpose: the same input always gives the same score,
so it can be tested and explained.
"""

import re

# Canonical skill name -> other ways postings write it.
# Left out on purpose because they collide with normal English words:
# "Go", "R", "C", "rest" ("the rest of the team"), "excel" ("excel at").
SKILL_ALIASES: dict[str, list[str]] = {
    "python": [],
    "javascript": ["js"],
    "typescript": ["ts"],
    "java": [],
    "c++": ["cpp"],
    "c#": ["csharp"],
    "golang": [],
    "rust": [],
    "ruby": [],
    "php": [],
    "sql": [],
    "postgresql": ["postgres"],
    "mysql": [],
    "mongodb": ["mongo"],
    "sqlite": [],
    "pandas": [],
    "numpy": [],
    "scikit-learn": ["sklearn"],
    "pytorch": [],
    "tensorflow": [],
    "machine learning": ["ml"],
    "django": [],
    "flask": [],
    "fastapi": [],
    "react": ["reactjs", "react.js"],
    "node.js": ["nodejs", "node"],
    "html": [],
    "css": [],
    "git": [],
    "docker": [],
    "kubernetes": ["k8s"],
    "aws": [],
    "azure": [],
    "gcp": ["google cloud"],
    "linux": [],
    "rest api": ["restful"],
    "graphql": [],
    "pytest": [],
    "ci/cd": [],
    "power bi": ["powerbi"],
    "tableau": [],
}

ALIAS_TO_CANONICAL = {
    alias: canonical
    for canonical, aliases in SKILL_ALIASES.items()
    for alias in [canonical, *aliases]
}


def canonical(skill: str) -> str:
    """'JS' -> 'javascript'; unknown skills are just lowercased."""
    name = skill.strip().lower()
    return ALIAS_TO_CANONICAL.get(name, name)


def _mentions(text: str, term: str) -> bool:
    """True if `term` appears as a whole word.

    Left side: a letter, digit or dot joins the word, so 'js' is not
    found inside 'node.js'. Right side: '+' and '#' join the word, so
    'c' would not match inside 'c++' or 'c#'.
    """
    pattern = rf"(?<![\w.]){re.escape(term)}(?![\w+#])"
    return re.search(pattern, text, flags=re.IGNORECASE) is not None


def match_score(posting: str, skills: list[str]) -> dict:
    my_skills = {canonical(skill) for skill in skills}

    # Vocabulary = known skills + the candidate's own skills.
    vocabulary: dict[str, set[str]] = {
        name: {name, *aliases} for name, aliases in SKILL_ALIASES.items()
    }
    for skill in my_skills:
        vocabulary.setdefault(skill, {skill})

    detected = sorted(
        name for name, terms in vocabulary.items()
        if any(_mentions(posting, term) for term in terms)
    )
    matched = [name for name in detected if name in my_skills]
    gaps = [name for name in detected if name not in my_skills]
    score = round(100 * len(matched) / len(detected)) if detected else None

    return {"score": score, "detected": detected, "matched": matched, "gaps": gaps}
