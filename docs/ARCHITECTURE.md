# ARCHITECTURE — 15-Stage Educational Data Intelligence Engine (V1.0)

## 1. End-to-End 15-Stage Pipeline

```mermaid
flowchart TD
    S1["01. Source Discovery\n(Websites, GitHub, PDFs, YouTube, Instagram, Notes)"]
    S2["02. Permission & License Gate\n(10-Way Flags, robots.txt, Terms, Rate Limits)"]
    S3["03. URL Discovery & Storage Estimator\n(Sitemaps, Internal Links, 3-Signal Topic Prediction)"]
    S4["04. Raw Metadata & Reference Storage\n(Canonical URLs, Checksums, Provenance)"]
    S5["05. Multi-Format Data Extraction\n(HTML, PDF, DOCX, PPTX, XLSX, IPYNB, Code, ZIP)"]
    S6["06. Media-to-Text & Visual Reconstruction\n(PaddleOCR, Formula LaTeX, Whisper/Captions, Diagrams)"]
    S7["07. Cleaning & Non-Educational Asset Exclusion\n(Ads, Logos, Promo GIFs, Thumbnails, Unicode Safety)"]
    S8["08. Normalization\n(Markdown, JSON, LaTeX, Preserved Code Indentation)"]
    S9["09. Taxonomy Classification\n(Category -> Subject -> Topic -> Subtopic -> Concept)"]
    S10["10. Mining, Clustering & Aggregation\n(Deduplication, Conflict Detection, Multi-Source Merge)"]
    S11["11. Quality Validation & Human Review\n(Importance Scoring, Verification Queue)"]
    S12["12. Knowledge Modelling & Vector Index\n(PostgreSQL FTS + pgvector + Knowledge Graph)"]
    S13["13. Leak-Free Dataset Preparation\n(Train / Val / Test JSONL, Training-Permitted Only)"]
    S14["14. AI Model Development\n(RAG Tutor First -> Classifiers -> Fine-Tuning Later)"]
    S15["15. Evaluation, EDA & Monitoring\n(Hallucination Checks, Storage & Coverage Dashboards)"]

    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9 --> S10 --> S11 --> S12 --> S13 --> S14 --> S15
```

---

## 2. Specialized Acquisition & Intelligence Subsystems

### A. URL Intelligence & Taxonomy Mapping Engine
- Imports all seed URLs from `source_registry/` (parsed from `Programming websites.md`, `aptitude websites.md`, `Youtube video.md`, `notes link.md`, `github notes.md`, `instagram img.md`).
- Uses **3 signals** (URL path + page title/headings + actual content/semantic embedding) to assign taxonomy and extraction profile.
- Runs a sample crawl first to feed the **Storage Estimator** before scaling.

### B. Non-Educational Asset Exclusion Engine
- Filters ads, sponsored blocks, cookie banners, tracking pixels, website/creator logos, app-store badges, decorative/promo GIFs, and decorative thumbnails using DOM classification (web), layout detection (PDF), slide classification (Instagram), and frame classification (video).
- Classifies each region by *educational purpose* so technical diagrams containing valid product names or IDE icons are never wrongly discarded.

### C. Instagram Educational Knowledge Extraction Engine (Integrated Adapter)
- **Stage 1 (Post Filter):** Classifies caption, hashtags, and profile metadata to identify educational posts (Programming, CS, Aptitude, English, Interview & Company Prep).
- **Stage 2 (Carousel Slide-Level Filter):** Evaluates each slide independently — rejects Slide 1 promotional covers or trailing ad slides while keeping slides with definitions, syntax, formulas, code, or Q&A.
- **Stage 3 (OCR & Importance Scoring 0–100):** Runs PaddleOCR + layout + formula recognition in `tmp_staging/`, scores educational value (`80–100` accept for validation, `60–79` review, `<60` reject/quarantine), sets `original_image_retained: false`, and deletes temporary image bytes.

### D. Transcript-First YouTube Knowledge Engine
- Priority order: (1) Official/authorized captions → (2) Authorized transcripts → (3) Local `faster-whisper` only when permitted → (4) Mark `transcript_unavailable` if no authorized route exists (never unauthorized video downloading).
- Segments transcripts by chapter/topic with exact timestamps.
- **Selective Visual Frame Analysis:** Samples frames *only* near teaching moments ("look at this code", slide/scene changes), deduplicates repeated frames, runs code/diagram OCR, links results to timestamps, and discards raw video frames.

### E. Visual Knowledge Reconstruction Engine
- Converts diagrams into structured machine-readable models stored in `data/08_diagram_models/`:
  - Algorithm Flowcharts → Directed Graph JSON
  - Logic Gates / Digital Circuits → Circuit JSON + Truth Table
  - UML / ER / Network / State Machines → Structured Node/Edge JSON
  - Math Graphs → Equation + Coordinate Data
  - Code Screenshots → Source Code + AST Metadata
- Enables interactive rendering later (Mermaid, SVG, React Flow, Three.js) without retaining source screenshots.

### F. Separate UI/UX Research Pipeline
- Stores structural observations (header/sidebar/footer layout, TOC, code copy widgets, responsive/accessibility patterns) into `data/11_uiux_research/` — completely isolated from the educational corpus.

---

## 3. Repository Directory Structure
```text
Incantum_Education_platform/
├── README.md
├── .env.example
├── docker-compose.yml
├── docs/                          # 15 Step-01 Blueprint & Governance Docs
├── source_registry/               # Categorized JSON manifests (programming, aptitude, notes, github, youtube, instagram, pdf)
├── apps/
│   ├── api/                       # FastAPI REST backend
│   ├── admin/                     # React 19 + TS + Vite Admin Control Center (The Line Studio aesthetic)
│   └── web/                       # Future Student Learning Platform
├── intelligence/
│   ├── permission_manager/        # 10-way policy gate, robots.txt, rate limiter
│   ├── acquisition/               # url_discovery, sitemap, crawler, github, youtube, instagram, zip_ingestion
│   ├── content_filter/            # language_filter (en/ta/symbols), ad/logo/gif/thumbnail detectors, importance scorer
│   ├── extraction/                # html, pdf, documents, github, image_ocr, video_transcript, visual_extraction, code, math, diagrams
│   ├── processing/                # cleaning, normalization, deduplication, clustering, aggregation, validation, provenance
│   ├── knowledge_engine/          # taxonomy, classifiers, concept_mapping, knowledge_graph, flowchart/logic_gate reconstruction
│   ├── dataset_builder/           # instruction, qa, code, math, tamil_english, leak-free splits, versioning
│   └── ai_engine/                 # embeddings, rag, evaluation, fine_tuning, model_registry
├── database/                      # Alembic migrations, SQLAlchemy schemas, taxonomy seeds
├── data/                          # 00_source_manifests .. 15_evaluation_datasets, tmp_staging, 99_quarantine
├── reports/                       # source, extraction, quality, eda, storage, model_evaluation reports
├── scripts/                       # PowerShell setup, start, validate, backup scripts
└── tests/                         # unit, integration, security, ocr, unicode, e2e
```
