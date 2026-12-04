# DESIGN — Incantum Admin Control Center & Platform Style System

**Visual Direction:** Inspired by **The Line Studio** editorial grotesk aesthetic — a crisp, card-free, shadow-free, zero-radius layout where hierarchy comes from oversized tight-leading grotesk typography, `1px` Ink hairlines, dashed safe-area guides, weight-300 slashes (`/`), and a single warm vermilion signal.

---

## 1. Color Tokens (Light-First Editorial Palette)

| Token Name | Hex | Role |
|---|---|---|
| `--color-studio-paper` | `#f8f8f8` | Primary content surfaces (tables, inspectors, docs, review panes) and text over vermilion/red |
| `--color-fog-gray` | `#dddee2` | Outer application canvas / stage behind panels and utility strips |
| `--color-ink` | `#0b0b0b` | All headlines, navigation, lists, data values, `1px` solid hairlines, and `1px` dashed safe-area guides |
| `--color-signal-vermilion` | `#ff391e` | Active nav dot + active label, critical role/status signals, and full-bleed sticky footer/action bar |
| `--color-reel-red` | `#ff0000` | Flat tint overlay for hero media / video-frame preview overlays only (never a general UI button fill) |
| `--color-logo-mist` | `#e8e9ee` | Stencil wordmark fill over red-tinted media |
| `--color-status-ok` | `#16a34a` | Subtle status dot only (`9999px`) for approved/healthy records |
| `--color-status-warn` | `#d97706` | Subtle status dot only (`9999px`) for pending/needs-review records |

---

## 2. Typography & Scale
- **Single Grotesk Voice:** `Inter Tight` (open substitute for `DenimWeb`), weights `300`, `400`, `440`, `470`, `500` (no heavy 700–800 bold weights).
- **Monospace (Data/Code Only):** `JetBrains Mono` for URLs, SHA-256 checksums, JSON, SQL, and extracted code blocks.
- **Tamil Unicode Fallback:** `Noto Sans Tamil` seamlessly paired for Tamil notes, formulas, and bilingual reviews.
- **Key Typographic Rules:**
  - Oversized flush-left section titles (`clamp(48px, 6vw, 120px)`, weight `500`, line-height `0.85`, tight negative tracking `-0.04em`).
  - Uppercase **Slash Eyebrows** (`11px`, weight `440`, `-0.11px` tracking) prefixed with weight-300 slashes: `/ SOURCE REGISTRY / 2026`.
  - Navigation items (`14px–20px` uppercase, weight `440`) separated by weight-300 slashes (`/`). Active item shows a `6px` `9999px` Signal Vermilion dot.

---

## 3. Geometry, Layout & Components
- **Border Radius:** `0px` everywhere (buttons, inputs, tables, image previews, split panes). `9999px` is reserved **exclusively** for small status/active-nav dots.
- **Elevation:** **Zero box-shadows, zero filled cards.** Separate sections with `1px solid #0b0b0b` hairlines, `1px dashed #0b0b0b` structural guides, and generous Studio Paper / Fog Gray planes.
- **Primary Actions (Arrow Underline Links):** Ink text over a `1px solid #0b0b0b` underline with a trailing arrow (`→`) and optional bracketed count (`[ 42 ]`), transitioning color smoothly (`0.3s–0.6s`).
- **Inputs:** Transparent `0px`-radius fields with a `1px solid #0b0b0b` bottom border (or `#f8f8f8` on vermilion bars) — no boxed form chrome.
- **Full-Bleed Edge-to-Edge Layout:** Flush-left alignment on a crisp `8px–16px` gutter; responsive across desktop (`>=1280px`), tablet, and mobile.

---

## 4. Required Admin Control Center Screens (Build One at a Time)
1. **Overview Dashboard** (`/ OVERVIEW`) — Real KPIs, pipeline health, active jobs, storage meter.
2. **Source Registry** (`/ SOURCES`) — Filterable table across all source categories + JSON import.
3. **URL Discovery Explorer** (`/ DISCOVERY`) — Frontier status, canonical URLs, 3-signal topic predictions.
4. **Permission & License Review** (`/ GOVERNANCE`) — 10-way permission matrix, `robots.txt`, policy approval.
5. **Crawl Job Monitor** (`/ CRAWLS`) — Live progress, domain concurrency, pause/cancel/retry.
6. **Document Extraction Monitor** (`/ DOCUMENTS`) — PDF/DOCX/PPTX/XLSX/ZIP extraction & confidence logs.
7. **GitHub Ingestion Monitor** (`/ GITHUB`) — Repo trees, license checks, commit provenance.
8. **YouTube Transcript Monitor** (`/ YOUTUBE`) — Playlist coverage, timestamped chapters, teaching-moment frames.
9. **Instagram Slide Review** (`/ INSTAGRAM`) — Slide-by-slide keep/reject badges, importance score (0–100), OCR preview.
10. **OCR & Formula Correction** (`/ OCR`) — Side-by-side extracted text, LaTeX math preview, code formatting editor.
11. **Visual Knowledge / Diagram Inspector** (`/ DIAGRAMS`) — Flowchart/logic-gate/UML JSON + live Mermaid/SVG preview.
12. **Topic & Subtopic Manager** (`/ TAXONOMY`) — Hierarchical tree editor with English + Tamil labels.
13. **Duplicate & Conflict Review** (`/ DUPLICATES`) — Exact/near/semantic duplicates & conflicting-answer resolution.
14. **Content Verification Queue** (`/ REVIEW`) — Split-pane approve/quarantine/reject with keyboard shortcuts (`A`, `R`, `J`, `K`).
15. **EDA & Data Quality Dashboard** (`/ EDA`) — Subject balance, language distribution, OCR confidence, coverage charts.
16. **Storage Estimator Dashboard** (`/ STORAGE`) — Measured vs. projected disk usage against the 100 GB workspace budget.
17. **Dataset Builder & Model Evaluation** (`/ AI-DATASETS`) — Leak-free train/val/test builder, RAG citation checks, evaluation scores.
18. **Takedown, Error & Audit Log Console** (`/ AUDIT`) — Cascading deletions, failed job retries, immutable audit history.

Every screen must implement explicit **Loading**, **Empty**, **Error**, **Permission-Denied**, and **Success** states, and meet WCAG 2.1 AA contrast.
