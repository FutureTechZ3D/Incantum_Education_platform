# USER_FLOWS — Incantum Educational Data Engine (V1.0)

## Flow 1: Source Onboarding, 10-Way Policy & Storage Estimation
1. Admin imports a categorized source manifest (`Programming websites.md`, `aptitude websites.md`, `Youtube video.md`, `github notes.md`, `notes link.md`, `instagram img.md`) or adds a single URL in `/ SOURCES`.
2. System deduplicates canonical URLs and sets all 10 permission flags to `false`.
3. Admin triggers **Preflight** (`robots.txt`, sitemap/API check) and configures the **10-Way Permission Matrix** in `/ GOVERNANCE`.
4. Admin runs **URL Discovery** (`/ DISCOVERY`) → 3-signal engine predicts `Subject → Topic → Subtopic` and language (`en`/`ta`/`bilingual`).
5. Before launching a full crawl, Admin runs **Storage Estimator** (`/ STORAGE`) on a small sample batch to verify measured vs. projected disk usage against the 100 GB workspace budget.

---

## Flow 2: Multi-Format Web, Document & GitHub Extraction
1. Admin schedules a crawl/extraction job in `/ CRAWLS`.
2. Specialized adapter fetches permitted pages/files (HTML via HTTPX/Trafilatura, Playwright fallback, GitHub API, PyMuPDF/DOCX/PPTX/XLSX, or safe ZIP inspection).
3. **Non-Educational Asset Exclusion Engine** strips ads, logos, app-store badges, cookie banners, and decorative GIFs while preserving provenance.
4. **Unicode & Symbol Guard** preserves English, Tamil, programming operators, code indentation, and LaTeX math without stripping special characters.
5. Output is stored in `data/04_structured_markdown/` + `data/05_structured_json/` + PostgreSQL `content_items` (`verification_status = "pending"`).

---

## Flow 3: Transcript-First YouTube Processing & Visual Reconstruction
1. Admin selects a playlist/video from `Youtube video.md` in `/ YOUTUBE`.
2. System fetches official captions / authorized transcripts (or runs local `faster-whisper` only if `allow_transcript_processing = true`; otherwise marks `transcript_unavailable`).
3. Transcript is punctuated, language-filtered (`en`/`ta`), and segmented into timestamped chapters.
4. **Selective Visual Analysis** samples frames *only* near teaching moments / slide changes, deduplicates repeated frames, runs PaddleOCR on code/slides, and invokes the **Visual Knowledge Reconstruction Engine** for flowcharts/logic gates → saves structured JSON in `data/08_diagram_models/` linked to timestamps.
5. Temporary media in `tmp_staging/` is deleted (`original_video_retained = false`).

---

## Flow 4: Instagram Carousel Slide-Level Filtering & OCR
1. Admin submits authorized Instagram educational post/profile URLs in `/ INSTAGRAM`.
2. **Stage 1 (Post Filter):** Classifies caption/metadata to confirm educational category (Programming, CS, Aptitude, English, Interview/Company Prep).
3. **Stage 2 (Slide-Level Filter):** Evaluates each carousel slide independently — rejects cover thumbnails and promotional/ad slides while keeping actual notes, formulas, code, and Q&A.
4. **Stage 3 (OCR & Scoring):** PaddleOCR + Formula OCR extracts text/code/LaTeX in `tmp_staging/`, computes **Educational Importance Score (0–100)**, sets `original_image_retained = false`, and deletes temporary images.
5. Slides scoring `60–79` (or low OCR confidence) enter `/ INSTAGRAM` & `/ OCR` for human review; slides `<60` or promotional are rejected/quarantined.

---

## Flow 5: Human Review, Deduplication, Approval & RAG Indexing
1. Reviewer opens `/ REVIEW` (split-pane editorial view) or `/ DUPLICATES`.
2. Reviewer inspects provenance, 10-way permissions, cleaned Markdown, code formatting, LaTeX formulas, reconstructed diagrams, and any conflicting answers across sources.
3. Reviewer clicks **Approve** (`A`) → record moves to `data/12_verified_knowledge/` and, if `allow_rag_indexing = true`, is chunked and embedded (`BAAI/bge-m3`) into PostgreSQL `pgvector` (respecting `is_metadata_only` when `allow_storage = false`).

---

## Flow 6: EDA Audit, Leak-Free Dataset Build & Takedown
1. Analyst opens `/ EDA` to inspect subject balance (e.g., Python vs. Digital Logic), OCR confidence, duplicate rate, and Tamil/English ratios to decide what to collect next.
2. When ready for AI training, Analyst uses `/ AI-DATASETS` to build a versioned JSONL dataset from `allow_model_training = true` + `human_verified` records only, grouped by `concept_group_id` so zero leakage occurs between `train`, `validation`, and `test`.
3. If a copyright takedown arrives, `super_admin` runs `/ AUDIT` → **Takedown**, cascading deletion across PostgreSQL, `pgvector`, and `data/`, permanently blocking re-crawl, and writing an immutable `audit_logs` entry.
