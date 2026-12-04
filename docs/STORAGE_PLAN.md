# STORAGE_PLAN — Text-First Local Workspace & Disk Estimator

**Strategy:** **Text-First Storage.** Avoid permanent storage of heavy raw videos and source images by default. Extract structured Markdown, JSON, JSONL, LaTeX, code, timestamped transcripts, and compact diagram JSON, then delete temporary media once extraction and quality validation succeed (subject to retention rules).

---

## 1. Local Data Directory Layout (`data/`)
```text
data/
├── 00_source_manifests/        # Normalized JSON registries & seed manifests
├── 01_raw_metadata/            # URLs, HTTP headers, checksums, provenance JSON
├── 02_raw_permitted_files/     # Retained ONLY when license & retention policy permit
├── 03_extracted_text/          # Raw extracted UTF-8 text & OCR outputs
├── 04_structured_markdown/     # Clean human-readable lessons & handbooks
├── 05_structured_json/         # Normalized knowledge records
├── 06_code_examples/           # Language-tagged code snippets & AST metadata
├── 07_equations/               # Validated LaTeX formulas & expressions
├── 08_diagram_models/          # Structured graph/circuit/UML/ER JSON & SVG
├── 09_video_transcripts/       # Timestamped YouTube transcripts & chapters
├── 10_instagram_ocr/           # Slide-level filtered OCR outputs (no raw images kept)
├── 11_uiux_research/           # Separate UI/UX pattern observations (JSON)
├── 12_verified_knowledge/      # Human-approved corpus ready for platform & RAG
├── 13_embeddings/              # Exportable vector snapshots / index backups
├── 14_training_datasets/       # Versioned JSONL/Parquet (approved_for_training only)
├── 15_evaluation_datasets/     # Independent leak-free benchmark sets
├── tmp_staging/                # Temporary media (images, frames, audio) — auto-cleaned
└── 99_quarantine/              # Low-confidence, non-en/ta, policy-blocked, or unsafe files
```

---

## 2. First-Stage Disk Allocation (100 GB Planning Envelope)
Keep AI model weights (Ollama / HuggingFace cache) budgeted **separately** from this educational corpus workspace.

| Allocation Bucket | Budget | Contents |
|---|---|---|
| Processed Educational Corpus | **25 GB** | `03`–`10`, `12_verified_knowledge` (Markdown, JSON, transcripts, OCR, diagrams) |
| Raw Permitted Docs & Metadata | **15 GB** | `00`, `01`, permitted `02_raw_permitted_files` |
| GitHub & Code Snapshots | **10 GB** | Authorized repo docs, notebooks, parsed source code |
| OCR / Diagrams / Temp Staging | **10 GB** | `tmp_staging/` (auto-purged after validated extraction) |
| Embeddings & Search Indexes | **10 GB** | PostgreSQL + `pgvector` indexes & `13_embeddings` |
| Training & Evaluation Datasets | **10 GB** | `14_training_datasets` & `15_evaluation_datasets` (JSONL/Parquet) |
| Logs, Backups & Safety Buffer | **20 GB** | Rotated JSON logs, DB dumps, `99_quarantine` |
| **Total First-Stage Workspace** | **100 GB** | Expand to external SSD / NAS when measured corpus exceeds 75% |

---

## 3. Why Transcript-First Video & No Permanent Image Storage
- **Full Video Archive (Avoided):** 1 hour of compressed video ≈ `0.5–3 GB` → 1,000 hours = `0.5–3 TB`.
- **Transcript + Teaching-Moment Visual JSON:** Thousands of hours of timestamped transcripts + extracted code/diagram JSON occupy only a few GB (`0.1–5 GB` for pilot/medium scale).
- **Instagram & PDF Images:** Decoded in `tmp_staging/` for PaddleOCR + layout/formula extraction, then deleted (`original_image_retained: false`) while preserving URL, slide/page number, bounding box, SHA-256 checksum, and OCR confidence.

---

## 4. Storage Estimator Formula (Built into Admin Dashboard)
Never guess disk usage before large crawls. Run a small sample batch first and compute:
```text
Estimated_Storage =
    Raw_Metadata + Permitted_Raw_Files
  + Extracted_Text + Structured_Markdown + Structured_JSON
  + Code_Records + Equation_Records + Diagram_Models
  + Embeddings + DB_Indexes + Temp_Staging + Retained_Versions
```
Every source adapter reports: `discovered_urls`, `approved_urls`, `avg_page_bytes`, `avg_extracted_bytes`, `duplicate_rate`, `rejected_asset_rate`, `actual_disk_bytes`, and `projected_disk_bytes` into the `storage_metrics` table.

---

## 5. Local Hardware Operating Limits
- **Hardware:** Windows laptop with **RTX 4050 (6 GB VRAM)** and **32 GB RAM**.
- **Rules:**
  - Run I/O crawlers and GPU OCR/embedding workers on separate queues (`CELERY_IO_CONCURRENCY=2`, `CELERY_GPU_CONCURRENCY=1`).
  - Use quantized 4-bit local LLMs (Ollama) and batch embedding generation.
  - Do **not** attempt foundation-model pretraining locally; use this machine for acquisition, OCR, EDA, RAG, and dataset curation.
