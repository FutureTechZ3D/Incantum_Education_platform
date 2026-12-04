# MASTER 105-PHASE ROADMAP — Incantum Data Collection & Extraction

**Core Rule:** Every single phase (`P001` &rarr; `P105`) is small, verifiable, and **must produce an Evidence File** in `evidence/Pxxx_evidence.md` (and/or `.json`) before moving to the next phase.  
**Active Scope:** **`P001` &ndash; `P085` = Data Collection, Extraction, Text-as-Prompt Visual/Video Conversion, Cleaning, Deduplication &amp; QA ONLY.**  
**Deferred Scope:** **`P086` &ndash; `P105` = Post-Collection (RAG, Data Mining, Data Modelling, AI Training)** &mdash; starts *only* after `P085` passes.

---

## 1. Internal vs. External Storage Strategy (Where Every Byte Lives)

| Storage Tier | Hardware / Location | Capacity | What Lives Here | Evidence File Location |
|---|---|---|---|---|
| **Internal (Hot — Active Dev)** | Laptop NVMe SSD (`d:\(Database`) | **100 GB Budget** | Codebase, PostgreSQL DB, `source_registry/`, `data/00..13` (cleaned Markdown, JSON, transcripts, OCR, `13_visual_and_video_prompts/`), `tmp_staging/` (auto-cleaned), `evidence/` | `evidence/` (tracked in Git) |
| **External (Warm/Cold — Scale &amp; Backups)** | External 1 TB SSD / Local NAS (or Backblaze B2 / Cloudflare R2 later) | **500 GB &ndash; 2 TB** | Full deep-crawl archives (&gt;75 GB), encrypted PostgreSQL weekly backups, permitted raw PDFs/books, future regenerated Incantum-branded 3D/NEET images &amp; videos, AI model weights (Ollama/LoRA) | `external_archive/MANIFEST_CHECKSUMS.json` mirrored to `evidence/` |
| **GitHub Repo (Versioned Source)** | `FutureTechZ3D/Incantum_Education_platform` | **&lt; 500 MB** | Docs, scripts, code, `source_registry/*.json`, empty topic folder scaffolds (`topic_manifest.json`), `evidence/*.md`, tests. **NEVER** raw media dumps, `.env`, or GB-scale crawls. | Git commits + tagged releases |

---

## 2. Total Time &amp; Size Summary Across All 105 Phases

| Phase Block | Focus | Days (Est.) | Internal Disk | External Disk |
|---|---|---|---|---|
| **P001 &ndash; P010** | Foundation, Hierarchy, Registry, Git &amp; Governance | 2 &ndash; 3 days | &lt; 0.2 GB | 0 GB |
| **P011 &ndash; P022** | PostgreSQL DB, FastAPI, 10-Way Gate, URL Discovery &amp; Storage Estimator | 4 &ndash; 6 days | 0.5 &ndash; 1.5 GB | 0 GB |
| **P023 &ndash; P036** | Static HTML, Playwright, PDF/DOCX/PPTX/XLSX/ZIP &amp; Asset Exclusion | 5 &ndash; 7 days | 2 &ndash; 6 GB | 2 GB backup |
| **P037 &ndash; P045** | GitHub Safe AST Ingestion &amp; Aptitude/Exam MCQ Engine | 3 &ndash; 4 days | 2 &ndash; 5 GB | 2 GB backup |
| **P046 &ndash; P056** | YouTube Transcript-First + Video-to-Prompt Script Pipeline | 4 &ndash; 6 days | 1 &ndash; 3 GB | 0 GB (no raw MP4) |
| **P057 &ndash; P067** | Instagram Slide-Level OCR + Local 169 Images &rarr; Brand Visual Prompts | 5 &ndash; 7 days | 1 &ndash; 2.5 GB | 1 GB backup |
| **P068 &ndash; P076** | Visual Diagram Reconstruction, 5-Layer Dedup, Clustering &amp; EDA | 4 &ndash; 6 days | 2 &ndash; 4 GB | 2 GB backup |
| **P077 &ndash; P085** | Admin Control Center UI (*The Line Studio*), Pilot Gate &amp; Full 699-URL Batch Run | 6 &ndash; 9 days | 20 &ndash; 60 GB | 30 &ndash; 80 GB archive |
| **SUBTOTAL (COLLECTION ONLY)** | **Verified Bilingual Corpus + Brand-Original Prompts Ready** | **~33 &ndash; 48 Days** | **~29 &ndash; 82 GB** | **~37 &ndash; 87 GB** |
| **P086 &ndash; P105** | *(Post-Collection)* RAG, Data Mining, Knowledge Modelling &amp; AI Datasets | +20 &ndash; 35 days | +10 &ndash; 18 GB | +50 &ndash; 200 GB |

---

## 3. Complete 105-Phase Execution Table

### Block 1: Foundation, Hierarchy &amp; Registry (`P001` &ndash; `P010`)
- **`P001` [DONE]** Audit local workspace (699 canonical URLs, 169 media files, 10 idea files) &rarr; *Internal* &rarr; `evidence/P001_P005_foundation_evidence.md`
- **`P002` [DONE]** Write 15 V1.0 Blueprint Docs + 77-page Master Blueprint PDF &rarr; *Internal + GitHub*
- **`P003` [DONE]** Create 19 pipeline layers + 242 Topic/Subtopic folders with `topic_manifest.json` &rarr; *Internal + GitHub*
- **`P004` [DONE]** Parse all 9 `.md`/bookmark files into `source_registry/*.json` (699 URLs, 0 dupes) &rarr; *Internal + GitHub*
- **`P005` [DONE]** Run `scripts/validate_registry.py` (100% pass, 10-way safe defaults) &rarr; *Internal + GitHub*
- **`P006`** Connect GitHub remote, add `.gitignore`, push foundation commit &rarr; *GitHub* &rarr; `evidence/P006_git_sync.md`
- **`P007`** Build `source_registry/taxonomy_seed.json` (EN + Tamil labels for all 242 subtopics) &rarr; *Internal*
- **`P008`** Define JSON schema for `visual_prompts.json` &amp; `video_script_prompts.json` (brand-original regeneration) &rarr; *Internal*
- **`P009`** Audit `Images content/` 169 files into `source_registry/local_images_manifest.json` &rarr; *Internal*
- **`P010`** Configure automated external-backup PowerShell script (`scripts/backup_external.ps1`) &rarr; *Internal + External SSD*

### Block 2: Database, Core API, 10-Way Gate &amp; Storage Estimator (`P011` &ndash; `P022`)
- **`P011`** Create `docker-compose.yml` (PostgreSQL 16 + `pgvector` + Redis) &rarr; *Internal*
- **`P012`** Scaffold FastAPI app (`apps/api/`) + Pydantic v2 config + `structlog` JSON logging &rarr; *Internal*
- **`P013`** Create Alembic migration 001: `sources`, `source_permissions` (10 flags), `source_urls`, `url_classifications` &rarr; *Internal*
- **`P014`** Create Alembic migration 002: `crawl_jobs`, `raw_documents`, `content_items`, `data_lineage`, `storage_metrics` &rarr; *Internal*
- **`P015`** Create Alembic migration 003: `code_examples`, `equations`, `diagrams`, `video_records`, `transcript_segments`, `instagram_posts`, `instagram_post_slides`, `question_bank` &rarr; *Internal*
- **`P016`** Implement JWT auth + RBAC (`super_admin`, `data_admin`, `reviewer`, `analyst`) &rarr; *Internal*
- **`P017`** Implement `/api/v1/sources` CRUD + bulk manifest import into PostgreSQL &rarr; *Internal*
- **`P018`** Build `robots.txt` fetcher &amp; `/api/v1/sources/{id}/preflight` checker &rarr; *Internal*
- **`P019`** Enforce 10-Way Permission Gate middleware + SSRF IP blocklist + security unit tests &rarr; *Internal*
- **`P020`** Build Sitemap &amp; Internal-Link URL Discovery worker writing to `source_urls` &rarr; *Internal*
- **`P021`** Build 3-Signal URL Intelligence classifier (URL path + title/headings + content) &rarr; *Internal*
- **`P022`** Build **Storage Estimator** (25-URL sample &rarr; projected GB vs 100 GB budget) &rarr; *Internal*

### Block 3: Web, Document &amp; Asset Exclusion Extractors (`P023` &ndash; `P036`)
- **`P023`** Build `BaseSourceAdapter` contract + Redis per-domain rate limiter (`2s` delay, max 2 concurrent) &rarr; *Internal*
- **`P024`** Build Static HTML Extractor (`HTTPX + BS4 + Trafilatura`) preserving headings, tables, fenced code &rarr; *Internal*
- **`P025`** Build Playwright Headless Fallback (permitted JS pages only; zero paywall/CAPTCHA bypass) &rarr; *Internal*
- **`P026`** Build Non-Educational Asset Exclusion Engine (ads, logos, app badges, cookie banners, promo GIFs) &rarr; *Internal*
- **`P027`** Build English + Tamil Unicode &amp; Technical Symbol Preservation test suite (`{} => && ∑ λ தமிழ்`) &rarr; *Internal*
- **`P028`** Build GeeksforGeeks &amp; W3Schools specialized adapters + Pilot test on Python Fundamentals &rarr; *Internal*
- **`P029`** Build Programiz, TutorialsPoint, freeCodeCamp &amp; The Odin Project adapters &rarr; *Internal*
- **`P030`** Build Metadata-Only adapter for Coursera, Udemy, NPTEL, Harvard PLL, VisuAlgo &rarr; *Internal*
- **`P031`** Build PyMuPDF Native PDF Extractor (`Book -> Chapter -> Section -> Page` hierarchy) &rarr; *Internal*
- **`P032`** Build Scanned PDF Page Router (OpenCV deskew + PaddleOCR + Formula LaTeX) &rarr; *Internal (GPU 1 worker)*
- **`P033`** Build `python-docx`, `python-pptx`, `openpyxl`, `ebooklib` extractors &rarr; *Internal*
- **`P034`** Build Hardened ZIP / 7Z Inspector (zip-bomb &gt;250 MB, path-traversal, depth &gt;3, executable block) &rarr; *Internal*
- **`P035`** Build Notion API adapter for `notes link.md` authorized handbooks &rarr; *Internal*
- **`P036`** Run Block 3 Integration Test &amp; Backup snapshot to External SSD &rarr; *Internal + External*

### Block 4: GitHub &amp; Aptitude/Exam MCQ Engines (`P037` &ndash; `P045`)
- **`P037`** Build GitHub REST API metadata + SPDX license verifier + commit SHA tracker &rarr; *Internal*
- **`P038`** Build Selective Repo Tree Filter (keep README/docs/ipynb/sql; skip `node_modules`/binaries) &rarr; *Internal*
- **`P039`** Build Secret/Token Scanner (quarantine leaked credentials) &amp; Safe AST Code Parser (zero execution) &rarr; *Internal*
- **`P040`** Build Jupyter Notebook (`.ipynb`) Markdown + Code Cell extractor &rarr; *Internal*
- **`P041`** Pilot-ingest 3 GitHub repos (`free-programming-books`, `free-technical-ebooks`, Tamil ebooks) &rarr; *Internal*
- **`P042`** Build Aptitude &amp; Reasoning MCQ schema validator (`question_bank`, options, solutions, exam tags) &rarr; *Internal*
- **`P043`** Build IndiaBIX &amp; ExamVeda topic/taxonomy metadata adapters &rarr; *Internal*
- **`P044`** Build Original vs. External MCQ provenance separator (never mix licensed &amp; original questions) &rarr; *Internal*
- **`P045`** Pilot-verify Percentages &amp; English Grammar MCQ extraction &rarr; *Internal*

### Block 5: YouTube Transcript-First &amp; Video-to-Prompt Pipeline (`P046` &ndash; `P056`)
- **`P046`** Build YouTube Data API v3 playlist expander for all 243 URLs in `youtube_playlists.json` &rarr; *Internal*
- **`P047`** Build Official Captions / Authorized Transcript fetcher (stores in `data/09_video_transcripts/`) &rarr; *Internal*
- **`P048`** Build Permitted `faster-whisper` (`small`, `int8_float16`, RTX 4050) fallback worker &rarr; *Internal (GPU)*
- **`P049`** Build Transcript Punctuation, English/Tamil filter &amp; Technical Term Protector &rarr; *Internal*
- **`P050`** Build Timestamped Chapter &amp; Topic Segmenter (`transcript_segments`) &rarr; *Internal*
- **`P051`** Build Selective Teaching-Moment Frame Sampler (slide/scene changes only; no 30 FPS dump) &rarr; *Internal (`tmp_staging/`)*
- **`P052`** Build Frame Code/Equation OCR linker (attaches extracted code to video timestamps) &rarr; *Internal*
- **`P053`** **NEW: Build Video-to-Brand-Prompt Converter** (`data/13_visual_and_video_prompts/video_script_prompts.json` &mdash; converts verified lesson transcripts into 100% original Incantum video scripts &amp; scene prompts) &rarr; *Internal*
- **`P054`** Enforce `tmp_staging/` auto-cleanup (`original_video_retained: false`) &rarr; *Internal*
- **`P055`** Pilot-run 5 Python/DSA videos (Bro Code + freeCodeCamp) end-to-end &rarr; *Internal*
- **`P056`** Audit YouTube pilot transcript accuracy, timestamps &amp; disk footprint &rarr; *Internal*

### Block 6: Instagram Slide OCR &amp; Local 169 Images &rarr; Brand Prompts (`P057` &ndash; `P067`)
- **`P057`** Build Instagram authorized URL / eligible API metadata connector (`instagram_posts`) &rarr; *Internal*
- **`P058`** Build Stage 1 Educational Post &amp; Caption Classifier (Programming, Aptitude, English, Interview) &rarr; *Internal*
- **`P059`** Build Stage 2 Carousel Slide-Level Filter (reject covers/ads/logos; keep notes/formulas/code/Q&amp;A) &rarr; *Internal*
- **`P060`** Integrate PaddleOCR + PP-DocLayout + Formula OCR on RTX 4050 (`1 GPU worker`) &rarr; *Internal*
- **`P061`** Build Educational Importance Scorer (`0-100`: &ge;80 accept, 60-79 review, &lt;60 reject) &rarr; *Internal*
- **`P062`** **NEW: Build Image-to-Brand-Prompt Converter** (`visual_prompts.json` &mdash; turns extracted diagram/infographic concepts into clean text prompts for future Incantum-branded image generation) &rarr; *Internal*
- **`P063`** Enforce `original_image_retained: false` + temp-image auto-purge after OCR &rarr; *Internal*
- **`P064`** Process Local `Images content/` Root (101 files): OCR + diagram extraction + prompt conversion &rarr; *Internal*
- **`P065`** Process Local `3d imagewe want to re ai styliz` (35), `unity` (11), `unreal` (10), `NEET` (12) &rarr; generate original Incantum regeneration prompts in `data/13_visual_and_video_prompts/` &rarr; *Internal*
- **`P066`** Pilot-run 100&ndash;200 authorized Instagram slides across all 4 categories &rarr; *Internal*
- **`P067`** Calibrate importance score weights &amp; OCR confidence thresholds from pilot review &rarr; *Internal*

### Block 7: Visual Diagram Reconstruction, 5-Layer Dedup &amp; EDA (`P068` &ndash; `P076`)
- **`P068`** Build Algorithm Flowchart Reconstructor &rarr; Directed Graph JSON (`data/08_diagram_models/`) &rarr; *Internal*
- **`P069`** Build Logic Gate &amp; Digital Circuit Reconstructor &rarr; Gate JSON + Truth Tables &rarr; *Internal*
- **`P070`** Build UML, ER, Network &amp; Math-Graph JSON Reconstructors &rarr; *Internal*
- **`P071`** Build Separate UI/UX Research Collector (`data/11_uiux_research/`, zero logos/badges) &rarr; *Internal*
- **`P072`** Build 5-Layer Deduplication Engine (URL, SHA-256, normalized MinHash, temp pHash, semantic/AST) &rarr; *Internal*
- **`P073`** Build Concept Clustering &amp; Multi-Source Aggregation with **Conflicting-Answer Detector** &rarr; *Internal*
- **`P074`** Build Topic Materializer (writes approved lessons, code, equations, prompts into `12_verified_knowledge/` leaf folders) &rarr; *Internal*
- **`P075`** Build Automated EDA &amp; Coverage Report Generator (`reports/eda_reports/` CSV/JSON/MD) &rarr; *Internal*
- **`P076`** Build Cascading Takedown API &amp; Immutable Audit Log verifier &rarr; *Internal*

### Block 8: Admin Control Center UI, Pilot Gate &amp; Full Batch Collection (`P077` &ndash; `P085`)
- **`P077`** Scaffold `apps/admin` (React 19 + TS + Vite + Tailwind) with *The Line Studio* tokens (`#f8f8f8`, `#dddee2`, `#0b0b0b`, `#ff391e`, `0px` radius) &rarr; *Internal*
- **`P078`** Build Admin Screens Batch 1: Login, `/ OVERVIEW`, `/ SOURCES`, `/ GOVERNANCE` &rarr; *Internal*
- **`P079`** Build Admin Screens Batch 2: `/ DISCOVERY`, `/ STORAGE`, `/ CRAWLS` live monitor &rarr; *Internal*
- **`P080`** Build Admin Screens Batch 3: `/ INSTAGRAM` slide reviewer, `/ OCR` editor, `/ DIAGRAMS` inspector &rarr; *Internal*
- **`P081`** Build Admin Screens Batch 4: `/ REVIEW` split-pane queue (A/R/J/K), `/ DUPLICATES`, `/ EDA`, `/ AUDIT` &rarr; *Internal*
- **`P082`** Run Full Pytest + Vitest + Playwright E2E Security &amp; Extraction Test Suite &rarr; *Internal*
- **`P083`** **PILOT GATE SIGN-OFF:** Verify Python + Binary Search + Percentages + Grammar + GitHub + YouTube + Instagram + Local Images + Brand Prompts + Measured Disk/Time &rarr; *Internal + GitHub Evidence*
- **`P084`** Execute Controlled Batch Collection across all approved 699 seed URLs (overnight batched runs, monitoring 75% disk cap) &rarr; *Internal + External SSD*
- **`P085`** Archive Verified V1.0 Collection Snapshot &amp; Checksums to External SSD/NAS &rarr; **COLLECTION PHASE COMPLETE** &rarr; *External SSD + GitHub Evidence*

---

### Block 9 (DEFERRED — Post-Collection Only): RAG, Data Mining, Data Modelling &amp; AI (`P086` &ndash; `P105`)
- **`P086` &ndash; `P090`** Chunking approved corpus (`allow_rag_indexing = true`), `BAAI/bge-m3` embeddings into `pgvector`, hybrid FTS+vector search, citation-grounded EN+TA RAG Tutor.
- **`P091` &ndash; `P095`** **Data Mining &amp; Knowledge Modelling:** Prerequisite graph mining, cross-subject concept linking, difficulty calibration, subject gap analysis, exam syllabus mapping.
- **`P096` &ndash; `P100`** **Brand-Original Media Studio:** Batch-generate Incantum-branded diagrams, 3D visuals, and educational video scripts/narration from `13_visual_and_video_prompts/` (stored on External SSD/CDN).
- **`P101` &ndash; `P105`** **AI Training Datasets &amp; Evaluation:** Export leak-free `train/val/test` JSONL (`allow_model_training = true` only), run independent hallucination/Tamil/code benchmarks, and prepare cloud fine-tuning experiments.
