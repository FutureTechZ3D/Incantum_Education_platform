# MODEL_DEVELOPMENT_PLAN — From Knowledge Corpus to Educational AI

**Core Principle:** Data collection is **not** model training. Build three distinct assets in sequence:
1. **Curated Educational Knowledge Corpus** (verified, attributed, bilingual)
2. **RAG Retrieval Index** (`pgvector` + PostgreSQL FTS over approved knowledge)
3. **Training & Evaluation Datasets** (permission-cleared, human-verified, leak-free JSONL)

Do **not** train a foundation LLM from scratch on a 6 GB VRAM laptop.

---

## 1. Five-Phase AI Development Roadmap

| Phase | Milestone | Capabilities | Hardware / Compute |
|---|---|---|---|
| **Phase 1** | **Educational Knowledge Base** | Collect permitted sources, OCR, normalize, classify, verify provenance | Local CPU + 6 GB GPU |
| **Phase 2** | **Educational RAG AI (First AI Priority)** | Hybrid FTS + `pgvector` retrieval, source-grounded answers, citations, English + Tamil tutoring | Local Ollama + `bge-m3` |
| **Phase 3** | **Educational Task Models** | Topic/subtopic classifier, Instagram slide usefulness classifier, OCR post-correction, difficulty predictor, duplicate matcher | Local 6 GB GPU (lightweight models) |
| **Phase 4** | **Fine-Tuned Educational Assistant** | LoRA/QLoRA fine-tuning of an appropriately licensed open base model on `approved_for_training` instruction datasets | Cloud GPU when dataset is validated |
| **Phase 5** | **Specialized Educational AI** | Domain-specialized Programming Mentor, Step-by-Step Math/Aptitude Tutor, Tamil-English Bilingual Teacher, Visual/Diagram Reasoner | Dedicated training compute |

---

## 2. Fourteen Target Training Dataset Categories
Only records with `allow_model_training = true` and `quality_status = "human_verified"` may enter `data/14_training_datasets/`:
1. Concept explanations (`en`, `ta`, bilingual)
2. Question answering (source-grounded)
3. Programming code generation
4. Code debugging & review
5. Algorithm & complexity reasoning
6. Step-by-step mathematics & aptitude solutions
7. Digital logic & logic-gate reasoning
8. Diagram & flowchart interpretation
9. English ↔ Tamil technical translation & explanation
10. Technical & HR interview Q&A
11. Personalized learning-path generation
12. Quiz & MCQ generation (original)
13. Student error correction & hints
14. Citation-grounded RAG response generation

---

## 3. Instruction Dataset Record Schema (JSONL)
```json
{
  "record_id": "EDU-PY-FUNCTION-0001",
  "language": "ta",
  "subject": "Programming",
  "topic": "Python",
  "subtopic": "Functions",
  "task_type": "concept_explanation",
  "instruction": "Python function என்றால் என்ன? எளிமையாக விளக்கவும்.",
  "context": "Approved verified reference snippet...",
  "expected_answer": "Python function என்பது மீண்டும் பயன்படுத்தக்கூடிய code block ஆகும்...",
  "code_examples": ["def greet(name):\n    return 'Hello ' + name"],
  "difficulty": "beginner",
  "source_references": ["DOC-000014"],
  "permission_status": "approved_for_training",
  "quality_status": "human_verified",
  "concept_group_id": "CONCEPT-PY-FUNCTIONS",
  "dataset_split": "train",
  "dataset_version": "1.0.0"
}
```

---

## 4. Anti-Leakage & Evaluation Rules
- **No Random Chunk Splitting:** Never split chunks from the same article, video transcript, or concept duplicate group across `train`, `validation`, and `test`. Always split by `source_document_id` / `concept_group_id` to prevent data leakage.
- **Subject Balance Auditing:** Use EDA reports to detect skew (e.g., 50,000 Python records vs. 100 Digital Logic records) before building balanced dataset versions.
- **Independent Benchmark Suite (`data/15_evaluation_datasets/`):** Measure factual accuracy, citation faithfulness, hallucination rate, code execution pass rate, math/formula correctness, and Tamil linguistic quality in `model_evaluations` before promoting any model or RAG update.
