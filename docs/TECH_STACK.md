# TECH_STACK — Incantum Educational Data & AI Platform (V1.0)

**Stack Authority Rule (Stage 0 Audit):** Earlier project notes proposed both *PostgreSQL + pgvector* and *MongoDB + Qdrant*. For this greenfield data workspace (`d:\(Database`), **PostgreSQL + `pgvector` + local filesystem** is the authoritative V1.0 stack because relational integrity, 10-way permission joins, taxonomy trees, audit logs, FTS, and vector search live cleanly in one engine. If integrating with an existing running Incantum repo, run Stage 0 Audit first and never create a duplicate database unnecessarily.

---

## 1. Authoritative V1.0 Technology Matrix

| Layer | Technology | Purpose |
|---|---|---|
| **Backend API** | Python 3.11+ + FastAPI + Pydantic v2 | REST APIs, OpenAPI contracts, RBAC, permission gate, job orchestration |
| **Primary Database** | PostgreSQL 16+ + SQLAlchemy / Alembic | Relational source registry, 10-way permissions, taxonomy, lineage, questions, datasets, audit logs |
| **Search & Vector DB** | PostgreSQL FTS + `pgvector` | Unified hybrid keyword + semantic retrieval without extra infra overhead in V1.0 |
| **Task Queue & Locks** | Python Workers → Redis + Celery | Start with async Python workers; enable Redis + Celery for multi-domain crawling & GPU queue isolation |
| **Local Storage** | Local Filesystem (`data/00..15`, `99_quarantine`) | Text-first Markdown, JSON, JSONL, LaTeX, diagrams, transcripts, and auto-cleaned `tmp_staging/` |
| **Web Crawling** | HTTPX + Scrapy + BeautifulSoup4 + `lxml` + Trafilatura | Polite sitemap discovery, static HTML crawling, clean readability extraction |
| **Browser Automation** | Playwright (Python, Headless Chromium) | Fallback **only** for permitted JS-rendered pages (never bypass logins/paywalls/CAPTCHAs) |
| **Official APIs** | GitHub REST/GraphQL, YouTube Data API v3, Notion API, Eligible Meta API | Authorized structured ingestion |
| **Document Parsing** | PyMuPDF (`fitz`), `python-docx`, `python-pptx`, `openpyxl`, `ebooklib`, `nbformat` | Native PDF, DOCX, PPTX, XLSX, EPUB, Jupyter notebooks, and safe ZIP inspection |
| **OCR & Layout** | PaddleOCR + PP-DocLayout + OpenCV | English + Tamil text OCR, layout/reading-order reconstruction, table & region detection |
| **Formula Recognition** | PaddleOCR Formula Recognition / local Math OCR (Mathpix if licensed) | Preserving mathematical equations as validated LaTeX |
| **Video Transcription** | Authorized Captions API → `faster-whisper` (only where permitted) | Transcript-first timestamped knowledge extraction |
| **Data Science & EDA** | Pandas + Polars + `datasketch` + SHA-256 | Schema validation, exact/near/semantic dedup, coverage & storage reports |
| **Local AI & Embeddings** | Ollama / LM Studio + `BAAI/bge-m3` (multilingual EN+TA) | Local RAG, topic classification, and bilingual embeddings on 6 GB VRAM |
| **Admin Frontend** | React 19 + TypeScript + Vite + Tailwind CSS | *The Line Studio* editorial grotesk Control Center (0px radius, 1px Ink rules) |
| **Testing & Quality** | Pytest + Vitest + Playwright | Unit, integration, security/permission, OCR/Unicode, and E2E tests |
| **Observability & DevOps** | `structlog` (JSON) + Docker Compose + PowerShell (`scripts/*.ps1`) | Local Windows-first setup, structured tracing, backups |

---

## 2. Local Hardware Profile & Concurrency Guardrails
- **Machine:** Windows + **NVIDIA RTX 4050 (6 GB VRAM)** + **32 GB RAM**.
- **Rules:**
  - Separate I/O workers (`CELERY_IO_CONCURRENCY=2`) from GPU workers (`CELERY_GPU_CONCURRENCY=1`) so PaddleOCR, `faster-whisper`, embeddings, and quantized Ollama never contend for 6 GB VRAM simultaneously.
  - Full local operation must work **without paid cloud AI APIs**.
  - Never run foundation-model pretraining locally.
