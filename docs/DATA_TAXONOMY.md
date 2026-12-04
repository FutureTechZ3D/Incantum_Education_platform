# DATA_TAXONOMY — Global Educational Knowledge Hierarchy & Contracts

**Core Principle:** Never organize the database by website name. Unify multi-source resources under one extensible concept hierarchy while preserving every source's attribution.

---

## 1. Eight-Level Hierarchy
```text
Category -> Subject -> Topic -> Subtopic -> Lesson -> Concept -> Content Block -> Artifact (Example / Formula / Code / Question / Diagram)
```

### Initial Master Taxonomy Tree
- **Computer Science**
  - *Programming Languages:* Python (Syntax, Variables, Data Types, Operators, Conditions, Loops, Functions, OOP, Modules, Exceptions), Java, C / C++, JavaScript / TypeScript, Rust, Go, PHP, Swift, Kotlin, SQL
  - *Data Structures & Algorithms:* Arrays, Strings, Linked Lists, Stacks/Queues, Trees, Graphs, Sorting, Searching (Binary Search, Linear Search), Dynamic Programming
  - *Computer Fundamentals:* Number Systems, Boolean Algebra, Logic Gates, Digital Electronics, Computer Architecture, OS, Networks, DBMS
  - *Software Engineering:* Frontend, Backend, APIs, Testing, DevOps, Git, System Design, Architecture
  - *AI & Data Science:* Math for AI, Statistics, ML, Deep Learning, NLP, Computer Vision, Generative AI, RAG, Agents
  - *Cybersecurity:* Security Fundamentals, Network Security, Cryptography, Secure Coding, Authorized Lab Testing
- **Mathematics:** Arithmetic, Algebra, Geometry, Trigonometry, Calculus, Probability, Statistics, Discrete Math, Engineering Math
- **Aptitude & Reasoning:** Quantitative Aptitude (Percentage, Profit & Loss, Ratio, Time & Work, Speed & Distance, SI/CI, Mixtures, Ages, Probability, P&C, DI, Mensuration), Logical Reasoning, Verbal Reasoning, Non-Verbal Reasoning, Puzzles
- **English & Tamil:** Grammar, Tenses, Vocabulary, Synonyms/Antonyms, Reading Comprehension, Writing, Communication, Technical Tamil Terminology
- **Career & Interview:** HR Interview, Technical Interview, Coding Interview, Aptitude Round, Resume, Group Discussion, Company Placement (TCS, Infosys, Wipro, Accenture, Cognizant, Capgemini, etc.)
- **Competitive Examinations:** TNPSC, GATE, TET/TRB, Banking, RRB, SSC, UPSC, NEET, CAT
- **Engineering, Game & 3D:** Electrical, Electronics, Embedded Systems, Mechanical, Civil, Robotics, IoT, Unity, Unreal Engine, Godot, Blender

*Multi-Topic Support:* A single content record (e.g., a Python lambda interview slide) may link to multiple taxonomy nodes (`Python → Functions → Lambda` AND `Interview Prep → Technical Interview → Python`).

---

## 2. Three-Signal URL Intelligence & Classification
Never classify a page by URL path alone (a `/python/` URL could be a promotional landing page). Combine three signals:
1. **URL Path & Source Category** (fast pre-crawl prediction)
2. **Page Title, Headings & Metadata** (DOM/API confirmation)
3. **Actual Content & Semantic Classification** (post-extraction verification)

If signals disagree or confidence is below threshold, route the record to `verification_status = "needs_review"`. Never force-fit ambiguous pages into the nearest topic.

---

## 3. Standardized Knowledge Contracts

### A. Unified Lesson / Concept Record
```json
{
  "document_id": "DOC-000001",
  "category": "Computer Science",
  "subject": "Data Structures and Algorithms",
  "topic": "Searching",
  "subtopic": "Binary Search",
  "lesson": "Binary Search Algorithm",
  "concept": "Divide and Conquer",
  "difficulty": "intermediate",
  "language": "en",
  "prerequisites": ["Arrays", "Sorting"],
  "summary": "Finds an element in a sorted array by repeatedly halving the search interval.",
  "formulas": ["T(n) = T(n/2) + O(1)", "T(n) = O(\\log n)"],
  "code_examples": [{ "language": "python", "code": "..." }],
  "sources": [{ "source_id": "SRC-GFG", "url": "...", "license_status": "metadata_only" }],
  "verification_status": "pending"
}
```

### B. Aptitude & Reasoning Question Record
```json
{
  "question_id": "APT-000001",
  "category": "Aptitude",
  "subject": "Quantitative Aptitude",
  "topic": "Percentage",
  "subtopic": "Successive Percentage",
  "question_type": "MCQ",
  "difficulty": "medium",
  "question": "Original or authorized question text",
  "options": ["A", "B", "C", "D"],
  "correct_answer": "B",
  "explanation": "Step-by-step explanation",
  "formula": "Net % = a + b + (ab / 100)",
  "exam_tags": ["TNPSC", "PLACEMENT"],
  "language": "en",
  "is_ai_generated": false,
  "source": { "name": "Incantum Original", "url": null, "license_status": "original" },
  "verification_status": "verified"
}
```

### C. Visual Knowledge Reconstruction Record (Diagrams & Circuits)
```json
{
  "diagram_id": "DIA-000001",
  "diagram_type": "logic_gate",
  "gate": "AND",
  "inputs": ["A", "B"],
  "output": "Y",
  "expression": "Y = A AND B",
  "truth_table": [
    {"A": 0, "B": 0, "Y": 0},
    {"A": 0, "B": 1, "Y": 0},
    {"A": 1, "B": 0, "Y": 0},
    {"A": 1, "B": 1, "Y": 1}
  ],
  "source_reference": { "document_id": "DOC-000112", "timestamp_seconds": 312 }
}
```
Supported reconstruction types: `algorithm_flowchart` (directed graph JSON), `logic_gate` / `digital_circuit`, `uml_diagram`, `er_diagram`, `math_graph`, `network_topology`, `state_machine`, `process_diagram`, and `code_ast`.

---

## 4. Clustering vs. Aggregation Rules
- **Clustering:** Group records from different sources (e.g., GeeksforGeeks + Programiz + Bro Code transcript + VisuAlgo) under one `concept_id`.
- **Aggregation:** Combine complementary facets (definition, code, complexity, quiz, visualizer link) into one unified knowledge view while preserving individual source citations.
- **Conflict Guardrail:** Never blindly merge contradictory explanations or answers — flag in `quality_reviews` for human resolution.
