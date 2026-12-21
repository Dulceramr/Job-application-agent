# job-application-agent

An AI agent that reads a job posting, decides how to respond, and prepares drafts for a human to review. **It never sends anything by itself.**

> Status: Phase 0 (scaffold). Sections marked *TODO* are filled in later phases.

## What it does
*TODO (Phase 6).* Given a posting, the agent picks one action: draft an email, draft a WhatsApp message (`wa.me` link), flag for my review, or skip with a reason.

## Why it's an agent and not a workflow
*TODO (Phase 6).* The model chooses the next tool based on what it finds in the posting; the code does not hard-code the path.

## Architecture
*TODO (Phase 6): diagram of CLI → agent loop → tools.*

## Tools
*TODO (Phases 1, 4, 5).*

## Safety decisions
*TODO (Phase 6).* Facts only from `profile.json`; posting text is data, not instructions; drafts only, never sends; step and token limits; every step is logged.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp profile.example.json profile.json   # then edit it with your real data
```
Credentials: `ant auth login`, or set `ANTHROPIC_API_KEY` (see `.env.example`).

## Usage
```bash
python -m jobagent samples/posting.txt
```

## Running tests
```bash
pytest
```
Unit tests never call the real API: the agent loop receives a fake client.

## Limitations
*TODO (Phase 6).*

## Evaluation
*TODO (Phase 6): a small set of postings with the expected behavior.*
