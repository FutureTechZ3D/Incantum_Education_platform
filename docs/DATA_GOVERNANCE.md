# DATA_GOVERNANCE — Permissions, Filtering, Language & Security Policy

**Scope:** Mandatory legal, ethical, quality, and security rules governing every source and record in the Incantum Educational Data Intelligence Engine.

---

## 1. Ten-Way Permission Matrix
Public accessibility does **not** equal permission to copy, publish, index, or train on content. Every source in `source_permissions` tracks ten independent permission flags:

| # | Permission Flag | Meaning |
|---|---|---|
| 01 | `allow_access` | Permitted to inspect metadata / URLs |
| 02 | `allow_download` | Permitted to fetch permitted document/page bytes |
| 03 | `allow_text_extraction` | Permitted to extract structured text/metadata |
| 04 | `allow_image_processing` | Permitted to run temporary OCR / diagram analysis |
| 05 | `allow_transcript_processing` | Permitted to ingest official captions / authorized transcripts |
| 06 | `allow_storage` | Permitted to retain normalized text (vs. metadata-only reference) |
| 07 | `allow_publication` | Permitted to display in the Incantum Learning Platform |
| 08 | `allow_rag_indexing` | Permitted to chunk and index in `pgvector` for AI Tutor retrieval |
| 09 | `allow_model_training` | Permitted to enter fine-tuning / training datasets |
| 10 | `allow_redistribution` | Permitted to export or redistribute under source license |

**Hard Compliance Rules:**
- Respect `robots.txt`, site terms, API quotas, rate limits, and copyright law.
- Never bypass logins, paywalls, CAPTCHAs, private Instagram sessions, or technical access controls.
- **GitHub:** Inspect repository license and per-file licenses; never execute arbitrary repository code during ingestion.
- **YouTube:** Use official captions / authorized transcripts first; do not download copyrighted videos as a fallback.
- **Instagram:** Use eligible Meta APIs, creator authorization, or user-submitted permitted URLs; OCR does not grant copyright ownership — always preserve source attribution.
- **Takedowns:** Support single-command cascading deletion by `source_id` or `document_id` across PostgreSQL, `pgvector`, and `data/`, with immutable `audit_logs`.

---

## 2. Non-Educational Asset Exclusion Engine
Exclude non-educational clutter from the learning corpus while preserving source attribution separately in provenance metadata (never erase watermarks to claim third-party work as original):

| Asset / Element | Decision |
|---|---|
| Ads, sponsored blocks, promotional banners | **Exclude** |
| Website logos, creator branding, Google Play / App Store badges | **Exclude** (unless the logo itself is the subject of a lesson) |
| Decorative / promotional GIFs & thumbnails | **Skip** |
| Cookie banners, popups, social widgets, tracking pixels | **Do not collect** |
| Watermarks / creator branding on slides | **Exclude from learning text; preserve attribution in provenance** |
| Educational diagrams, flowcharts, logic gates, code screenshots | **Keep & structurally reconstruct** |
| Educational animations | **Process selectively when authorized & high-value** |

**Region-Purpose Rule:** Never blindly delete every image containing a small icon or product name; classify the *educational purpose* of each DOM/PDF/slide/frame region.

---

## 3. English + Tamil Language & Symbol Preservation Policy
**Supported Natural Languages:**
- **English (`en`)**
- **Tamil (`ta`)** — full Unicode preservation (உயிரெழுத்து, மெய்யெழுத்து, உயிர்மெய், ஆய்த எழுத்து, combining marks)
- **English–Tamil Mixed (`bilingual` / Tanglish)** where educationally meaningful
- Other natural languages are excluded from the primary corpus or quarantined (`data/99_quarantine/`).

**Critical Rule — Never Strip Technical Symbols as Noise:**
Language filtering applies only to prose, **never** to programming syntax, identifiers, commands, paths, or math notation. Preserve Unicode code points, indentation, whitespace, case sensitivity, and subscripts/superscripts for:
- Alphabet & digits: `A–Z`, `a–z`, `0–9`, binary/octal/hex (`0xFF`, `0b1010`)
- Keyboard & brackets: `! @ # $ % ^ & * ( ) - _ + = [ ] { } < > ' " \``
- Programming operators & punctuation: `== != === !== <= >= && || ! ~ << >> ++ -- ; : , . ? ... -> => :: # // /* */`
- Paths & escapes: `/ \ \\ \n \t \0`
- Mathematics & logic: `± × ÷ √ ∑ ∏ ∫ ∞ ≠ ≤ ≥ ≈ ∂ ∆ π θ ∈ ∉ ⊂ ∪ ∩ ∀ ∃ ∧ ∨ ¬ ⇒ ⇔`
- Digital logic & engineering: `AND OR NOT NAND NOR XOR XNOR ° µ Ω Δ λ α β γ`

Maintain **original text**, **normalized text**, and **corrected text** as separate versions.

---

## 4. Safe Archive & Code Ingestion Security
- **ZIP / 7Z Protection:** Inspect manifest before extraction; enforce max file count, max uncompressed size (zip-bomb defense), max nesting depth, path-traversal blocking, symlink rejection, password-archive quarantine, and executable exclusion by default.
- **Repository Security:** Scan for leaked secrets/tokens (quarantine immediately); parse code via AST/static parsers only — never execute downloaded scripts in the host process.
- **Network Security:** Enforce SSRF protection (block private/loopback IP ranges) and strict domain allowlists.
