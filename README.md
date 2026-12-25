# Multi-Agent Debate and Consensus Framework

A full-stack prototype for exploring structured LLM discussions with retrieval-augmented context. The repository currently stores the application under a duplicated archive-style directory:

`Multi-Agent-Debate-and-Consensus-Framework-main/Multi-Agent-Debate-and-Consensus-Framework-main/`

The commands below use that path as `PROJECT_DIR`. Moving the application to the repository root would simplify setup and is a separate structural change.

## What is implemented

- FastAPI backend with SQLAlchemy models and REST routes
- Next.js frontend
- A debate orchestrator that creates a plan, gathers independent agent responses, runs up to three rounds of peer feedback, and asks an arbiter to synthesize a final answer
- Additional prompts for compliance, explainability, historical consistency, bias review, and verification
- Document ingestion and retrieval code using a local sentence-transformer/FAISS path when available, with lightweight mock fallbacks
- Backend tests under `backend/tests`

The roles are prompt-based calls through one LLM client; the code does not run agents as separate services or concurrently. The normal OpenAI path uses `gpt-4o-mini`; without an API key, the client returns simulated responses.

## Architecture and execution flow

```mermaid
flowchart LR
    U[Next.js UI] -->|REST / JWT| API[FastAPI API]
    API --> DB[(SQLAlchemy database)]
    API --> O[Debate orchestrator]
    API --> R[RAG service]
    R --> E[Local embeddings or mock fallback]
    E --> V[FAISS or in-memory retrieval]
    O --> P[Planner]
    P --> A[Research, domain, risk, reviewer prompts]
    A --> D[Up to three feedback rounds]
    D --> AR[Arbiter synthesis]
    AR --> C[Compliance, explanation, history, bias, verification prompts]
    C --> DB
    DB --> U
```

Each stage is sent sequentially through the same LLM client. The orchestrator persists round records and yields progress events. RAG retrieval supplies document chunks to prompts when available. A final confidence value combines model-provided arbiter and verifier scores with an agreement score; this is a heuristic, not a statistically calibrated probability.

## Requirements

- Python 3.10–3.12 recommended
- Node.js 20 or newer recommended
- Optional Docker Compose
- Optional OpenAI API key for live model responses

The backend requirements include FastAPI, SQLAlchemy, LangChain packages, FAISS, sentence-transformers, and evaluation/test packages. The local embedding model may download on first use. The offline path is a simulation and should not be interpreted as model output or factual verification.

## Run locally

From the repository root:

```bash
PROJECT_DIR="Multi-Agent-Debate-and-Consensus-Framework-main/Multi-Agent-Debate-and-Consensus-Framework-main"
cd "$PROJECT_DIR/backend"
python -m venv .venv
```

Activate the environment, then install and start the API:

```bash
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run.py
```

The backend is configured for port 8000. Start the frontend in another terminal:

```bash
cd Multi-Agent-Debate-and-Consensus-Framework-main/Multi-Agent-Debate-and-Consensus-Framework-main/frontend
npm ci
npm run dev
```

The frontend expects the API at `http://localhost:8000/api/v1` unless its configuration says otherwise. For container startup, run `docker compose up --build` from `PROJECT_DIR`.

Set `OPENAI_API_KEY` in your environment to use the configured OpenAI client. Do not commit keys. The checked-in Compose file currently includes a development secret value; replace it with a local environment variable before using the stack outside a disposable local environment.

## Tests

The repository includes tests for dataset handling, debate orchestration, and RAG behavior. From the backend directory:

```bash
python -m pytest tests -v
```

These tests have not been run as part of this documentation change. No pass count or performance result is claimed.

## Results and limitations

No benchmark results are reported here. The code contains fallback responses, estimated token/cost accounting, heuristic agreement and citation checks, and example benchmark data. Those mechanisms do not establish factual accuracy, hallucination reduction, calibrated confidence, or production readiness. Review outputs against source documents and treat them as experimental.

## Future improvements

- Move the application directory to the repository root and update paths
- Add configuration validation and remove committed secret defaults
- Separate prompts, provider adapters, and orchestration logic
- Add deterministic unit tests for consensus, errors, and retrieval edge cases
- Evaluate with a documented dataset split, baselines, and reproducible metrics
- Add request limits, timeouts, structured logging, and upload validation
