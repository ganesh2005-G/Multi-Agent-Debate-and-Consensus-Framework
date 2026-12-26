# Multi-Agent Debate and Consensus Framework

[![CI](https://github.com/ganesh2005-G/Multi-Agent-Debate-and-Consensus-Framework/actions/workflows/ci.yml/badge.svg)](https://github.com/ganesh2005-G/Multi-Agent-Debate-and-Consensus-Framework/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-16-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?style=flat-square&logo=typescript&logoColor=white)
![FAISS](https://img.shields.io/badge/FAISS-RAG-0467DF?style=flat-square)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=flat-square&logo=docker&logoColor=white)

A full-stack **FastAPI + Next.js** prototype for exploring structured multi-persona LLM discussions with retrieval-augmented context (RAG), session persistence, PDF report export, and benchmark dataset inspection.

---

## Problem Statement

Single-pass LLM prompts often omit competing perspectives, operational risks, and source grounding in complex domains (Healthcare, Finance, Legal, Technology, Education). This project explores turning a single user query into an inspectable, multi-stage workflow with planning, specialized critique rounds, retrieval grounding, synthesis, and post-hoc review stored in a relational database.

---

## Key Features

- **FastAPI Backend**: Modular REST routers for authentication (JWT), debate orchestration (including SSE streaming), RAG document ingestion, evaluation runs, and dataset exploration, persisted with SQLAlchemy.
- **Next.js 16 / React 19 Frontend**: TypeScript + Tailwind CSS web workspace with pages for:
  - Executive Dashboard (`/`)
  - Interactive Debate Board (`/debate`)
  - RAG Document Hub (`/documents`)
  - Dataset Explorer (`/dataset`)
  - Evaluation Suite (`/evaluation`)
  - Analytics Dashboard (`/analytics`)
  - Authentication (`/login`)
- **Sequential Multi-Persona Orchestration**: Walks each query through Planner, Research, Domain Expert, Risk Analyst, Critical Reviewer, conditional Devil's Advocate, Arbiter synthesis, Compliance, Explainability, Historical Consistency, Bias review, and Verification prompts via a single OpenAI client wrapper (`gpt-4o-mini` when `OPENAI_API_KEY` is configured).
- **Hybrid RAG Pipeline**: Text/PDF chunking, local `SentenceTransformer('all-MiniLM-L6-v2')` embeddings with `faiss.IndexFlatIP` vector search (falling back to deterministic mock embeddings and NumPy cosine similarity when ML packages are unavailable), regex query rewriting, hybrid vector/keyword reranking, and sentence-overlap citation checking.
- **PDF Report Export**: Generates downloadable session reports with ReportLab.
- **Benchmark Dataset Integration**: Includes scripts and a checked-in processed split (`80` train / `20` evaluation) of `Multi-Agent-LLMs/DEBATE` (`critical_expert_debate_majority_consensus`).
- **Automated Testing & CI**: `pytest` suite (`test_dataset.py`, `test_debate.py`, `test_rag.py`) and GitHub Actions workflow testing backend pytest and frontend production build.

> **Prototype Scope Note**: All agent roles run **sequentially** through a single LLM client rather than as separate concurrent services. When `OPENAI_API_KEY` is unset (or an API call fails), `OpenAIClient` falls back to keyword-based simulated responses so the UI and tests can run offline. Confidence estimates, citation overlap checks, and several comparative baseline metrics in `eval_service.py` are heuristic or randomized—no verified hallucination-reduction or benchmark accuracy claims are made.

---

## System Architecture

```mermaid
flowchart LR
    UI["Next.js 16 UI (TypeScript / Recharts)"] -->|REST / JWT / SSE| API["FastAPI API (:8000)"]
    API --> AUTH["JWT Auth Service"]
    API --> DB[("SQLAlchemy DB\n(SQLite / Postgres)")]
    API --> RAG["RAG Service"]
    API --> ORCH["Debate Orchestrator"]
    API --> EVAL["Evaluation & Dataset Service"]

    RAG --> EMB["all-MiniLM-L6-v2\n(or Mock Fallback)"]
    EMB --> VDB[("FAISS IndexFlatIP\n(or NumPy Cosine)")]

    ORCH --> P["Planner Prompt"]
    P --> R1["Research / Expert / Risk / Reviewer"]
    R1 --> R2["Cross-Critique Rounds (up to 3)"]
    R2 --> ARB["Arbiter Synthesis"]
    ARB --> POST["Compliance / Explainability / Bias / Verifier"]
    POST --> DB
    ORCH --> PDF["ReportLab PDF Export"]
```

---

## Execution Sequence Diagram

<img width="100%" alt="Debate Execution Sequence Diagram" src="https://github.com/user-attachments/assets/0d057f8a-9a9b-499f-b105-e5355a8e8198" />

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python 3.12, FastAPI, Pydantic, SQLAlchemy, Uvicorn, passlib/bcrypt, python-jose (JWT), ReportLab |
| **Frontend** | Next.js 16, React 19, TypeScript 5, Tailwind CSS 4, Recharts, Framer Motion, Lucide |
| **AI / Retrieval** | OpenAI API (`gpt-4o-mini`), LangChain, `sentence-transformers`, `faiss-cpu`, NumPy, NLTK, `rouge-score` |
| **Data & Infra** | SQLite (default) / PostgreSQL, Docker, Docker Compose, GitHub Actions, Pytest |

---

## Folder Structure

```text
.
├── backend/
│   ├── app/
│   │   ├── api/endpoints/     # auth, debate, rag, evaluation, dataset routers
│   │   ├── core/              # config.py (env-based settings), security.py (JWT/bcrypt)
│   │   ├── db/                # SQLAlchemy engine & session setup
│   │   ├── models/            # User, Document, DebateSession, DebateRound, Evaluation, Experiment
│   │   ├── schemas/           # Pydantic request/response schemas
│   │   ├── services/          # auth, debate_orchestrator, rag_service, eval_service, pdf_service
│   │   └── main.py            # FastAPI entrypoint & CORS
│   ├── tests/                 # test_dataset.py, test_debate.py, test_rag.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── app/                   # Next.js App Router pages (debate, documents, dataset, evaluation, analytics, login)
│   ├── components/            # Shared Sidebar component
│   ├── Dockerfile
│   └── package.json
├── data/debate/
│   └── processed_dataset.json # Processed 80/20 split of Multi-Agent-LLMs/DEBATE (100 samples)
├── scripts/
│   ├── download_debate.py
│   └── prepare_debate_dataset.py
├── .github/workflows/ci.yml
├── .env.example
├── .gitignore
└── docker-compose.yml
```

---

## REST API Reference

| Group | Method | Endpoint | Purpose |
| :--- | :--- | :--- | :--- |
| **Auth** | `POST` | `/api/v1/auth/register` | Register user account |
| **Auth** | `POST` | `/api/v1/auth/login` | Obtain JWT access token |
| **Debate** | `POST` | `/api/v1/debate/sessions` | Run debate (`?stream=true` for SSE) |
| **Debate** | `GET` | `/api/v1/debate/sessions` | List user debate sessions |
| **Debate** | `GET` | `/api/v1/debate/sessions/{id}` | Retrieve session transcript & rounds |
| **Debate** | `POST` | `/api/v1/debate/sessions/{id}/feedback` | Submit thumbs rating & comment |
| **Debate** | `GET` | `/api/v1/debate/sessions/{id}/pdf` | Export session report as PDF |
| **RAG** | `POST` | `/api/v1/rag/upload` | Upload & index domain document |
| **RAG** | `GET` | `/api/v1/rag/documents` | List indexed documents |
| **RAG** | `POST` | `/api/v1/rag/query` | Retrieve & rerank document chunks |
| **Evaluation** | `POST` | `/api/v1/evaluation/evaluate` | Run comparative baseline evaluation |
| **Evaluation** | `GET` | `/api/v1/evaluation/analytics` | Fetch aggregate dashboard metrics |
| **Dataset** | `GET` | `/api/v1/dataset/status` | Check local benchmark availability |
| **Dataset** | `GET` | `/api/v1/dataset/samples` | Inspect train/evaluation samples |

Interactive OpenAPI docs are available at `http://localhost:8000/docs` when running the backend.

---

## Getting Started

### Prerequisites
- **Python** `3.10–3.12`
- **Node.js** `20+`
- **Docker & Docker Compose** *(optional)*
- **OpenAI API key** *(optional; simulated offline fallback runs when omitted)*

### Option 1: Docker Compose

Copy `.env.example` to `.env` and set a high-entropy `SECRET_KEY` (and optional `OPENAI_API_KEY`):

```bash
cp .env.example .env
# Generate a signing key:
python -c "import secrets; print(secrets.token_urlsafe(32))"

docker compose up --build
```

- **Frontend**: `http://localhost:3000`
- **Backend API**: `http://localhost:8000`
- **Swagger UI**: `http://localhost:8000/docs`

### Option 2: Local Development

**Backend (FastAPI):**

```bash
cd backend
python -m venv .venv

# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
# .\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
python run.py
```

**Frontend (Next.js):**

```bash
cd frontend
npm ci
npm run dev
```

---

## Automated Testing

From `backend/`:

```bash
python -m pytest tests -v
```

CI runs both `pytest` (backend) and `npm ci && npm run build` (frontend) on every push and pull request to `main`.

---

## Dataset Pipeline

To re-download and re-split the `Multi-Agent-LLMs/DEBATE` benchmark (`critical_expert_debate_majority_consensus`):

```bash
python scripts/download_debate.py
python scripts/prepare_debate_dataset.py
```

---

## Future Improvements

- Replace heuristic/randomized comparison baselines in `eval_service.py` with reproducible live-model evaluation runs.
- Add async/parallel agent execution across independent Round 1 personas.
- Introduce strict Pydantic configuration validation and Alembic database migrations.
- Expand deterministic unit tests for edge cases, error handling, and consensus stopping conditions.
- Add upload size/MIME validation, rate limiting, and structured request logging.

---

## License

No explicit license file is currently included in this repository. All rights reserved by the author unless otherwise specified.
