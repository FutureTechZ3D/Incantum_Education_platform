# TASKS — Incantum Educational Data Engine (12-Phase Execution Roadmap)

Execute phases in order with measurable test evidence at every gate.

---

## Phase 0: Blueprint & Existing Project Audit
- [x] Complete all 15 Step-01 planning & governance documents (`docs/*`, `README.md`, `.env.example`).
- [ ] Audit existing workspace & target GitHub repo (`FutureTechZ3D/Incantum_Education_platform`), document reuse/gap findings in `docs/EXISTING_PROJECT_AUDIT.md`, and configure `.gitignore`.

## Phase 1: Source Registry & Master Taxonomy
- [ ] Parse all actual URLs from `Programming websites.md`, `aptitude websites.md`, `Youtube video.md`, `notes link.md`, `github notes.md`, `education platform,.md`, `data structure visualization.md`, and `instagram img.md` into deduplicated `source_registry/*.json` manifests.
- [ ] Write `scripts/validate_registry.py` to verify schema compliance and zero duplicate canonical URLs.
- [ ] Seed PostgreSQL taxonomy (`database/seeds/taxonomy_seed.json`) with English + Tamil labels.

## Phase 2: Database, 10-Way Permission Gate & Storage Estimator
- [ ] Create `docker-compose.yml` for PostgreSQL 16 + `pgvector` and Redis.
- [ ] Scaffold FastAPI backend (`apps/api/`) + Alembic migrations for all 27+ tables.
- [ ] Implement JWT/RBAC auth, 10-way `source_permissions` gate, `robots.txt` checker, and domain rate limiter.
- [ ] Build URL Discovery Engine (sitemaps, internal links, 3-signal topic prediction) and **Storage Estimator** (`/api/v1/storage/estimate/{source_id}`).

## Phase 3: Website & Multi-Format Document Extraction
- [ ] Build HTML extractor (HTTPX + BeautifulSoup + Trafilatura + Playwright fallback).
- [ ] Build Document extractors: PyMuPDF (native + scanned page routing), `python-docx`, `python-pptx`, `openpyxl`, `ebooklib`, `nbformat`, and safe ZIP inspector.
- [ ] Implement Non-Educational Asset Exclusion Engine (ads, logos, badges, promo GIFs) and Unicode/Tamil/code-symbol preservation tests.

## Phase 4: GitHub & Safe Code Extraction
- [ ] Build GitHub REST/GraphQL adapter (repo metadata, SPDX license check, commit provenance, README/docs/notebooks/SQL/code tree, secret scanner).
- [ ] Exclude `node_modules`, `dist`, `build`, and compiled binaries by default; parse code safely via AST without execution.

## Phase 5: YouTube Transcript-First & Visual Pipeline
- [ ] Build YouTube metadata + official caption / authorized transcript collector (with optional permitted `faster-whisper` fallback).
- [ ] Implement timestamped chapter segmentation, code/formula extraction, selective teaching-moment frame sampling, and temp-media auto-cleanup.

## Phase 6: Instagram Educational Image & Slide Engine
- [ ] Build Stage 1 post/caption classifier and Stage 2 carousel slide-level filter (keep notes/formulas/code/Q&A; reject covers/ads/promos).
- [ ] Integrate PaddleOCR + layout analysis + Formula OCR + Educational Importance Scoring (`0–100`) with `original_image_retained = false`.

## Phase 7: Visual Reconstruction, Cleaning, Deduplication & Aggregation
- [ ] Build Visual Knowledge Reconstruction Engine for flowcharts (`algorithm_flowchart`) and logic gates (`logic_gate` + truth tables) → `data/08_diagram_models/`.
- [ ] Implement exact/normalized/semantic/code/formula deduplication, conflicting-answer detection, and multi-source concept clustering.

## Phase 8: Data Science, EDA & Admin Control Center UI
- [ ] Build automated EDA & Storage reporting (`/api/v1/eda/*`, CSV/JSON/Markdown exports).
- [ ] Scaffold `apps/admin` (React 19 + TS + Vite + Tailwind) using **The Line Studio** editorial design tokens (`#f8f8f8`, `#dddee2`, `#0b0b0b`, `#ff391e`, 0px radius, 1px Ink hairlines, weight-300 slashes).
- [ ] Build and verify Admin screens one at a time (Overview, Sources, Governance, Discovery, Crawls, Instagram Slides, OCR/Diagrams, Review Queue, EDA, Storage, Audit/Takedown).

## Phase 9: Controlled Multi-Subject Pilot Gate
- [ ] Run end-to-end pilot: Python Fundamentals, Binary Search, Percentages, English Grammar, 2–3 GitHub repos, 3–5 YouTube transcripts, 100–200 Instagram slides, and sample PDFs/DOCX.
- [ ] Produce measured Pilot Report (disk usage, OCR accuracy, duplicate rate, taxonomy accuracy, citation faithfulness).

## Phase 10–12: RAG Educational AI, Leak-Free Datasets & Scale
- [ ] Index approved knowledge in PostgreSQL FTS + `pgvector` (`BAAI/bge-m3`) and launch local RAG AI Tutor (English + Tamil with source citations).
- [ ] Build leak-free `train`/`validation`/`test` JSONL Dataset Builder (`allow_model_training = true` only) and evaluation benchmark suite.
- [ ] Scale source registry in controlled batches with scheduled recrawls, backups, and release verification.
