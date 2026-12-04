# API_DOCUMENTATION — Incantum Educational Data Engine (V1.0)

**Base URL (Local Dev):** `http://localhost:8000/api/v1`  
**OpenAPI / Swagger:** `http://localhost:8000/docs`  
**Auth:** Bearer JWT (`super_admin`, `data_admin`, `reviewer`, `analyst`)

---

## 1. Auth & System Health
- `POST /api/v1/auth/login` — Issue JWT access token.
- `GET /api/v1/auth/me` — Current user & role.
- `GET /api/v1/health` (Public) — Status of FastAPI, PostgreSQL + `pgvector`, Redis, Ollama, and local `data/` disk free space.

---

## 2. Source Registry & 10-Way Governance
- `GET /api/v1/sources` — Filter by `source_type`, `source_category`, `health_status`, `allow_storage`.
- `POST /api/v1/sources` — Register a source (deduplicates canonical domain/seed URL; defaults all 10 permission flags to `false` until reviewed).
- `POST /api/v1/sources/import-manifest` — Bulk-import a validated `source_registry/*.json` manifest.
- `POST /api/v1/sources/{source_id}/preflight` — Check `robots.txt`, sitemap/API availability, and policy markers without crawling.
- `PUT /api/v1/sources/{source_id}/permissions` (`super_admin`) — Update the 10-way permission flags (`allow_access`, `allow_download`, `allow_text_extraction`, `allow_image_processing`, `allow_transcript_processing`, `allow_storage`, `allow_publication`, `allow_rag_indexing`, `allow_model_training`, `allow_redistribution`) + rate limits.
- `POST /api/v1/sources/{source_id}/pause` — Pause domain crawling immediately.

---

## 3. URL Intelligence, Storage Estimator & Crawl Jobs
- `POST /api/v1/discovery/{source_id}/run` — Run sitemap / API / internal-link discovery + 3-signal URL classification. Blocked (`403`) if `allow_access = false`.
- `GET /api/v1/discovery/{source_id}/urls` — List discovered URLs with predicted subject/topic/language and crawl status.
- `POST /api/v1/storage/estimate/{source_id}` — Run a small sample batch and compute measured vs. projected disk usage (`storage_metrics`).
- `GET /api/v1/storage/summary` — Workspace usage breakdown vs. the 100 GB budget.
- `POST /api/v1/crawls/jobs` — Schedule a crawl/extraction job (`source_id`, `max_urls`, `extraction_profile`).
- `GET /api/v1/crawls/jobs` & `GET /api/v1/crawls/jobs/{job_id}` — Monitor progress, checkpoints, and errors.
- `POST /api/v1/crawls/jobs/{job_id}/cancel` & `POST /api/v1/crawls/jobs/{job_id}/retry-failed`.

---

## 4. Specialized Media & Extraction Endpoints
- `POST /api/v1/documents/upload` — Ingest authorized local PDF, DOCX, PPTX, XLSX, EPUB, or safe ZIP archive.
- `GET /api/v1/youtube/videos` & `POST /api/v1/youtube/{video_id}/process` — Transcript-first ingestion + timestamp segmentation + selective teaching-moment frame OCR.
- `GET /api/v1/instagram/posts` & `GET /api/v1/instagram/posts/{post_id}/slides` — Inspect carousel slide-level decisions (`keep`/`reject`), importance scores (`0–100`), and OCR text.
- `POST /api/v1/instagram/slides/{slide_id}/override` — Reviewer overrides keep/reject or edits OCR/LaTeX output.
- `GET /api/v1/diagrams/{diagram_id}` & `PUT /api/v1/diagrams/{diagram_id}` — Inspect or verify reconstructed flowchart/logic-gate/UML JSON.

---

## 5. Review Queue, Duplicates, Taxonomy & Search
- `GET /api/v1/review/queue` — Filter pending/needs-review items by source, language (`en`/`ta`/`bilingual`), OCR confidence, or quality score.
- `GET /api/v1/review/{document_id}` — Full inspection payload (provenance, 10-way permission snapshot, Markdown, code blocks, LaTeX equations, diagrams, lineage).
- `POST /api/v1/review/{document_id}/decision` — `approved`, `quarantined`, or `rejected` + multi-topic taxonomy assignment. Approving triggers `pgvector` indexing (only if `allow_rag_indexing = true`).
- `GET /api/v1/duplicates` & `POST /api/v1/duplicates/{group_id}/resolve` — Inspect exact/semantic duplicates and resolve conflicting answers.
- `GET /api/v1/taxonomy/tree` — Full `Category → Subject → Topic → Subtopic` tree (`en` + `ta`).
- `GET /api/v1/search` — Hybrid PostgreSQL FTS + `pgvector` semantic search over **approved** knowledge only (`?q=binary search&language=ta&subject=DSA&limit=10`).

---

## 6. EDA, Dataset Builder, Evaluation & Takedown
- `GET /api/v1/eda/summary` & `POST /api/v1/eda/generate` — Source, content, video, OCR, language, and subject-balance EDA reports (JSON/CSV/Markdown).
- `POST /api/v1/datasets/build` (`super_admin` / `analyst`) — Build a versioned, leak-free `train`/`validation`/`test` JSONL dataset from `allow_model_training = true` + `human_verified` records only.
- `GET /api/v1/datasets/{version_id}/leakage-report` — Verify zero concept/document overlap across splits.
- `GET /api/v1/evaluations` — Inspect RAG citation faithfulness, accuracy, and hallucination reports.
- `POST /api/v1/takedown` (`super_admin`) — Cascading delete across PostgreSQL, `pgvector`, and `data/`, plus permanent policy block + `audit_logs` record.
