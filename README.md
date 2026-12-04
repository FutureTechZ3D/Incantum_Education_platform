# INCANTUM LEARNING — Unified Educational Data Research & Knowledge Engine (V1.0)

> **One Platform. Every Subject. Structured Knowledge. Interactive Learning. AI Teaching.**

Incantum IDIE is a permission-aware, bilingual (**English + Tamil**), **text-first** multimodal data acquisition and knowledge engineering platform. It converts approved websites, GitHub repositories, PDFs/notes, YouTube playlists, and authorized Instagram educational carousels into verified, topic-wise structured knowledge (Markdown, JSON, JSONL, LaTeX, code, timestamped transcripts, and diagram models) to power the **Incantum Learning Platform** and **Educational RAG AI Tutor**.

---

## Step 01 Complete Planning Blueprint (15 Files)

| Document | Focus |
|---|---|
| [`docs/PRD.md`](docs/PRD.md) | Vision, 4 data domains, workspace source divisions, and controlled multi-subject pilot |
| [`docs/DESIGN.md`](docs/DESIGN.md) | *The Line Studio* editorial grotesk design system & 18 Admin Control Center screens |
| [`docs/TECH_STACK.md`](docs/TECH_STACK.md) | FastAPI, PostgreSQL + `pgvector`, PaddleOCR, `faster-whisper`, Ollama (`bge-m3`), RTX 4050 6GB guardrails |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | 15-stage pipeline, Non-Educational Asset Exclusion, Instagram Slide Engine, YouTube Transcript-First, Visual Reconstruction |
| [`docs/DATABASE_SCHEMA.md`](docs/DATABASE_SCHEMA.md) | PostgreSQL + `pgvector` schema (27+ entities, 10-way permissions, lineage, storage metrics, datasets) |
| [`docs/API_DOCUMENTATION.md`](docs/API_DOCUMENTATION.md) | FastAPI `/api/v1` REST contracts for governance, discovery, storage estimation, OCR/slides, review, EDA, and takedowns |
| [`docs/USER_FLOWS.md`](docs/USER_FLOWS.md) | End-to-end admin, reviewer, analyst, and compliance journeys |
| [`docs/ACCEPTANCE_CRITERIA.md`](docs/ACCEPTANCE_CRITERIA.md) | Measurable quality, security, Unicode, OCR, anti-leakage, and pilot release gates |
| [`docs/TASKS.md`](docs/TASKS.md) | 12-phase incremental execution roadmap |
| [`docs/DATA_GOVERNANCE.md`](docs/DATA_GOVERNANCE.md) | 10-way permission matrix, asset exclusion, English + Tamil + symbol preservation, safe ZIP/GitHub ingestion |
| [`docs/DATA_TAXONOMY.md`](docs/DATA_TAXONOMY.md) | 8-level global taxonomy, 3-signal URL classification, standardized lesson/MCQ/diagram JSON contracts |
| [`docs/STORAGE_PLAN.md`](docs/STORAGE_PLAN.md) | Text-first `data/00..15` layout, 100 GB first-stage workspace budget, and Storage Estimator formula |
| [`docs/MODEL_DEVELOPMENT_PLAN.md`](docs/MODEL_DEVELOPMENT_PLAN.md) | 5-phase AI roadmap (Knowledge Base → RAG → Classifiers → Fine-Tuning), 14 dataset categories, anti-leakage rules |
| [`.env.example`](.env.example) | Environment variable template (safe placeholders only — never commit `.env`) |

---

## Local Setup (Upcoming — Phase 2)
```powershell
Copy-Item .env.example .env
docker compose up -d
alembic upgrade head
uvicorn apps.api.main:app --reload
```

## Repository
- **GitHub:** `https://github.com/FutureTechZ3D/Incantum_Education_platform.git`
- **Security Rule:** Never commit `.env`, API keys, credentials, or unauthorized raw third-party media dumps.
