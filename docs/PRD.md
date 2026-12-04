# PRD — Incantum Unified Educational Data Research & Knowledge Engine (V1.0)

**Product Identity:** **INCANTUM LEARNING** — *One Platform. Every Subject. Structured Knowledge. Interactive Learning. AI Teaching.*  
**Subsystem:** Educational Data Acquisition & Knowledge Intelligence Engine (IDIE)  
**Target Repository:** `FutureTechZ3D/Incantum_Education_platform`  
**Natural Languages:** English, Tamil, and English–Tamil mixed technical content (preserving all programming syntax, math notation, and Unicode symbols)

---

## 1. Strategic Architecture (Three Connected Products)
1. **Product 01 — Educational Knowledge Engine (Current Focus):** Permission-aware discovery, extraction, OCR, transcription, cleaning, diagram reconstruction, deduplication, taxonomy clustering, and EDA across all approved sources.
2. **Product 02 — Global Learning Platform:** Student-facing lessons, coding playgrounds, aptitude/exam practice, DSA/logic-gate visualizations, and interactive learning paths.
3. **Product 03 — Educational AI:** Source-grounded RAG AI Tutor first; task classifiers and fine-tuned domain models later on verified, permission-cleared datasets.

> **Core Recommendation:** Do **not** train an AI model from scratch first. Build a verified, bilingual, text-first Educational Knowledge Database first — that is the startup's foundation.

---

## 2. Four Independent Data Domains
To keep the AI corpus clean and legally compliant, data is separated into four independent domains (sharing source references, but with distinct policies and storage paths):
- **A. Educational Knowledge Corpus:** English/Tamil explanations, programming code, algorithms, aptitude Q&A, math formulas, interview prep.
- **B. Visual & Structural Knowledge Corpus:** Flowcharts, logic-gate circuits, UML/ER/network diagrams, math plots, code screenshots, and video teaching frames reconstructed into structured JSON/SVG.
- **C. Software UI/UX Research Corpus (Separate):** Layout, navigation, component, responsive, and accessibility observations from permitted reference sites for Incantum's own product design (never copying third-party logos, trade dress, or badges).
- **D. AI Training & Evaluation Corpus:** Human-verified, training-permitted instruction pairs, debugging examples, step-by-step math, Tamil–English pairs, and leak-free evaluation benchmarks.

---

## 3. Source Divisions & Workspace Inventory
Grounded in the actual files in this workspace:
1. **Programming Websites (`Programming websites.md`):** GeeksforGeeks, W3Schools, Codecademy, Coddy, TutorialsPoint, Programiz, TutorialsTeacher, freeCodeCamp, The Odin Project, Harvard Professional Learning.
2. **Aptitude & Examination Websites (`aptitude websites.md`):** IndiaBIX, ExamVeda, Testbook, PrepInsta (quantitative, DI, verbal/non-verbal reasoning, HR/technical interviews, placement papers, engineering/CS MCQs).
3. **Notes, PDFs & Documents (`notes link.md`, `education platform,.md`, `data structure visualization.md`):** Notion handbooks, freeCodeCamp handbooks, NPTEL/Coursera/Udemy/DeepLearning.AI metadata, VisuAlgo/Algorithm Visualizer/USFCA, PDFs, DOCX, PPTX, XLSX, EPUB, ZIPs.
4. **GitHub & Open-Source Knowledge (`github notes.md`):** `free-programming-books`, `free-technical-ebooks`, `Reverse-Engineering`, Tamil ebooks, notebooks (`.ipynb`), docs, SQL, code (license-checked, never auto-executed).
5. **YouTube Video Knowledge (`Youtube video.md`):** Bro Code, freeCodeCamp, Treehouse, LearnCode.academy, DesignCourse, Programming with Mosh, Traversy Media — **transcript-first** (official captions → authorized transcription → selective teaching-moment frame OCR).
6. **Instagram Educational Images (`instagram img.md`):** Authorized public programming cheat sheets, aptitude formulas, English grammar notes, interview & company-prep carousels — **slide-level filtering** (reject covers/ads/promos, OCR useful slides, `original_image_retained: false`).

---

## 4. Controlled First Pilot (Before Full-Scale Crawling)
Prove the entire 15-stage pipeline end-to-end on a focused, measurable pilot:
- **Programming:** Python Fundamentals (GeeksforGeeks, W3Schools, Programiz, TutorialsPoint, freeCodeCamp)
- **DSA:** Binary Search (+ VisuAlgo reference)
- **Aptitude:** Percentages (IndiaBIX / ExamVeda metadata + original verified MCQs)
- **English:** Grammar / Tenses
- **GitHub:** 2–3 license-verified educational repositories
- **YouTube:** 3–5 permitted Python/DSA video transcripts with timestamped chapters
- **Instagram:** 100–200 authorized educational carousel slides across Programming, Aptitude, English, and Interview Prep
- **Documents:** Representative text PDF, scanned PDF, and DOCX notes

Only scale after the pilot passes all measurable gates in [`ACCEPTANCE_CRITERIA.md`](ACCEPTANCE_CRITERIA.md).
