# ImmigrationRAG

A multi-agent Retrieval-Augmented Generation assistant that answers U.S. immigration and visa questions using official public documentation (USCIS, U.S. Department of State, Study in the States) instead of a language model's unverified memory.

This is an informational assistant, not a source of legal advice. See [docs/project_spec.md](docs/project_spec.md) for full scope and motivation.

## Documentation

- [docs/project_spec.md](docs/project_spec.md) - overview, motivation, scope, success criteria
- [docs/architecture.md](docs/architecture.md) - the agent pipeline and each agent's responsibilities
- [docs/decisions.md](docs/decisions.md) - why each major technical choice was made
- [docs/milestones.md](docs/milestones.md) - the build plan, milestone by milestone

## Current status

Milestone 1 (project setup) is complete: a working FastAPI backend skeleton with typed configuration loaded from environment variables.

## Backend setup

Requirements: Python 3.12, [uv](https://docs.astral.sh/uv/).

```bash
cd backend
cp .env.example .env
uv sync
uv run uvicorn app.main:app --reload
```

Then check `http://127.0.0.1:8000/health`.

Run tests:

```bash
cd backend
uv run pytest
```
