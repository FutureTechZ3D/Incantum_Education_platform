# ACCEPTANCE_CRITERIA — Incantum Educational Data Engine (V1.0)

No module or stage is complete without automated test evidence and observable outputs.

---

## 1. Governance, Security & 10-Way Permissions
- [ ] Every source defaults to all 10 permission flags `false` until explicitly approved by `super_admin`.
- [ ] Attempting discovery, crawling, RAG indexing, or training-dataset export without the corresponding flag is blocked (`403`) and logged in `audit_logs`.
- [ ] Crawler obeys `robots.txt`, domain allowlists, SSRF protection, and per-domain rate limits; never bypasses logins, paywalls, or CAPTCHAs.
- [ ] ZIP ingestion blocks path traversal, zip bombs, symlinks, and executables; GitHub ingestion never executes arbitrary repository code.
- [ ] Zero secrets in Git history or frontend bundles; `.env` is gitignored.

## 2. Language, Unicode & Non-Educational Asset Exclusion
- [ ] English (`en`), Tamil (`ta` Unicode), and English–Tamil mixed (`bilingual`) text pass cleanly without encoding corruption; other natural languages are quarantined.
- [ ] Programming operators, indentation, whitespace, escape sequences, and math symbols (`± × ÷ √ ∑ ∫ λ => && {} <>`) survive cleaning intact.
- [ ] Ads, website/creator logos, Google Play / App Store badges, decorative GIFs, cookie banners, and promotional thumbnails are excluded from learning content while preserving source provenance.

## 3. Text-First Multimodal Extraction & Reconstruction
- [ ] **Web & Docs:** HTML, Markdown, native PDF, scanned PDF (PaddleOCR), DOCX, PPTX, XLSX, and `.ipynb` preserve headings, tables, code blocks, and LaTeX equations.
- [ ] **YouTube:** Transcript-first ingestion produces timestamped chapter segments; selective teaching-moment frame OCR links code/diagrams to timestamps; `original_video_retained = false`.
- [ ] **Instagram:** Carousel slide-level filter rejects promotional covers/ads while preserving useful note/formula/code/Q&A slides; importance score (`0–100`) routes slides properly; `original_image_retained = false`.
- [ ] **Visual Knowledge Reconstruction:** At least flowchart (`algorithm_flowchart`) and logic-gate (`logic_gate` + truth table) diagrams convert into validated JSON models in `data/08_diagram_models/`.

## 4. Deduplication, Taxonomy, Storage & Anti-Leakage
- [ ] 3-signal URL + heading + content classifier maps records to `Category → Subject → Topic → Subtopic` (supporting multi-topic links) and routes low-confidence items to `needs_review`.
- [ ] Exact, normalized, semantic, code, and formula duplicates are grouped in `duplicate_groups`; conflicting answers are flagged and never blindly merged.
- [ ] Storage Estimator measures real sample disk usage and projects total workspace consumption against the 100 GB budget before full crawls.
- [ ] Dataset Builder exports only `allow_model_training = true` + `human_verified` records and passes automated zero-leakage checks across `train`/`validation`/`test`.

## 5. Controlled Multi-Subject Pilot Gate
Before scaling to all registered sources, the pipeline passes end-to-end across:
- **Python Fundamentals** + **Binary Search (DSA)** + **Percentages (Aptitude)** + **Grammar (English)**
- **2–3 GitHub repos** + **3–5 YouTube transcripts** + **100–200 Instagram slides** + **representative PDF/DOCX files**
- Verified by Pytest (unit, integration, security, Unicode/OCR), Vitest (Admin UI), Playwright (E2E review flow), real EDA report, and RAG answers with traceable source citations.
