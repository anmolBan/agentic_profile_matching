# Agentic Profile Matching

[![CI](https://github.com/anmolBan/agentic_profile_matching/actions/workflows/ci.yml/badge.svg)](https://github.com/anmolBan/agentic_profile_matching/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An AI recruiting assistant that reads a job description, retrieves the most relevant resumes from a vector store, and asks an LLM to rank and compare candidates. The pipeline is a **LangGraph** state machine served by **FastAPI**, with a **Streamlit** UI on top.

## How it works

```text
Job description
      │
      ▼
┌──────────────┐   ┌─────────────────────┐   ┌─────────────────┐   ┌─────────────────┐
│  parse_jd    │──▶│ retrieve_candidates │──▶│ rank_candidates │──▶│ generate_report │──▶ result
│ (LLM extract │   │ (ChromaDB + MiniLM  │   │ (LLM scoring)   │   │ (LLM comparison)│
│ requirements)│   │  embeddings)        │   │                 │   │                 │
└──────────────┘   └─────────────────────┘   └─────────────────┘   └─────────────────┘
```

1. **Parse**: `gpt-4o-mini` extracts structured requirements (skills, experience, etc.) from the job description.
2. **Retrieve**: resumes are embedded with `sentence-transformers/all-MiniLM-L6-v2` and stored in ChromaDB; the top matches are retrieved by similarity.
3. **Rank**: the LLM scores each retrieved candidate against the requirements.
4. **Report**: the LLM writes a comparison report of the top candidates.

A `/refine` endpoint re-runs the pipeline with extra recruiter criteria appended to the job description.

## Tech stack

| Layer | Tools |
|---|---|
| Agent orchestration | LangGraph, LangChain |
| LLM | OpenAI `gpt-4o-mini` |
| Embeddings / vector DB | sentence-transformers, ChromaDB |
| Resume parsing | PDF, DOCX and TXT parsers |
| API | FastAPI, Uvicorn |
| UI | Streamlit |

## Project structure

```text
backend/
  app.py            FastAPI app (/match, /refine)
  agent/            LangGraph state, nodes, tools and graph
  rag/              embedder, Chroma vector store, ingestion, retrieval
  parser/           PDF / DOCX / TXT resume parsers
  utils/ranking.py  LLM deep-screening helpers
  data/             sample resumes and job descriptions
frontend/
  streamlit_app.py  Streamlit UI that calls the API
```

## Getting started

**Prerequisites:** Python 3.11+ and an OpenAI API key.

```bash
git clone https://github.com/anmolBan/agentic_profile_matching.git
cd agentic_profile_matching/backend

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env              # then set OPENAI_API_KEY
```

Ingest the sample resumes into the vector store (run from `backend/`):

```bash
python -m rag.ingest
```

Start the API:

```bash
uvicorn app:app --reload          # http://127.0.0.1:8000/docs
```

In another terminal, start the UI:

```bash
streamlit run ../frontend/streamlit_app.py
```

## API

| Method | Path | Body | Description |
|---|---|---|---|
| `POST` | `/match` | `{ "job_description": "..." }` | Run the full matching pipeline |
| `POST` | `/refine` | `{ "job_description": "...", "additional_criteria": "..." }` | Re-run with extra criteria |

## Development

Code style is enforced with [Ruff](https://docs.astral.sh/ruff/) (config in `pyproject.toml`) and checked in CI:

```bash
pip install ruff
ruff check .
ruff format --check .
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow.

## License

[MIT](LICENSE) © Anmol Bansal
