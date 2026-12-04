# DATABASE_SCHEMA — PostgreSQL + pgvector Unified Knowledge Schema (V1.0)

**Authoritative Engine:** PostgreSQL 16+ with `pgvector` and `pg_trgm` / Full-Text Search (FTS)  
**Migrations:** Alembic (`database/migrations/`)  
**Audit Rule:** If integrating with an existing running Incantum database, inspect existing tables in Stage 0 and reuse equivalent entities before running migrations.

---

## 1. Entity Relationship Overview

```mermaid
erDiagram
    sources ||--|| source_permissions : "10-way policy"
    sources ||--o{ source_urls : "discovers"
    source_urls ||--o| url_classifications : "3-signal predicts"
    sources ||--o{ crawl_jobs : "schedules"
    crawl_jobs ||--o{ raw_documents : "collects"
    raw_documents ||--o{ content_items : "extracts"
    content_items ||--o{ code_examples : "contains"
    content_items ||--o{ equations : "contains"
    content_items ||--o{ diagrams : "reconstructs"
    content_items ||--o{ content_chunks : "embeds in pgvector"
    subjects ||--o{ topics : "contains"
    topics ||--o{ subtopics : "contains"
    concepts ||--o{ content_relationships : "links"
    sources ||--o{ video_records : "ingests"
    video_records ||--o{ transcript_segments : "segments"
    sources ||--o{ instagram_posts : "ingests"
    instagram_posts ||--o{ instagram_post_slides : "filters per slide"
    dataset_versions ||--o{ dataset_records : "publishes"
```

---

## 2. Core Table Groups (27+ Logical Entities)

### Group A: Source Registry, 10-Way Permissions & Discovery
1. **`sources`**: `source_id` (PK), `source_name`, `source_type` (`website`, `github`, `youtube`, `instagram`, `notes`, `pdf`, `manual`), `source_category`, `domain` (indexed), `seed_url` (unique), `supported_languages` (`TEXT[]`), `extraction_profile`, `source_priority`, `health_status`, `last_verified_at`, `created_at`.
2. **`source_permissions`**: `source_id` (PK/FK), `license_reference`, `robots_allowed`, `robots_checked_at`, `crawl_delay_seconds`, `max_concurrency`, and the **10 explicit boolean flags**: `allow_access`, `allow_download`, `allow_text_extraction`, `allow_image_processing`, `allow_transcript_processing`, `allow_storage`, `allow_publication`, `allow_rag_indexing`, `allow_model_training`, `allow_redistribution`, `reviewed_by`, `updated_at`.
3. **`source_urls`**: `url_id` (PK), `source_id` (FK), `canonical_url` (unique), `original_url`, `parent_url`, `discovery_method`, `crawl_priority`, `crawl_status` (`queued`, `crawling`, `fetched`, `failed`, `skipped_policy`, `blocked`), `http_status`, `retry_count`, `discovered_at`, `last_processed_at`.
4. **`url_classifications`**: `url_id` (PK/FK), `content_type`, `predicted_subject_id`, `predicted_topic_id`, `predicted_subtopic_id`, `detected_language`, `confidence_score`, `educational_relevance`, `needs_review` (Boolean).
5. **`crawl_jobs`**: `job_id` (PK), `source_id` (FK), `job_type`, `status`, `target_count`, `processed_count`, `failed_count`, `checkpoint_cursor`, `started_at`, `finished_at`, `created_by`.
6. **`raw_documents`**: `raw_id` (PK), `source_id` (FK), `url_id` (FK), `job_id` (FK), `canonical_url`, `mime_type`, `sha256_hash` (indexed), `storage_path` (in `data/01_raw_metadata` or permitted `02_raw_permitted_files`), `permission_snapshot` (JSONB), `fetched_at`.

### Group B: Structured Educational Knowledge & Artifacts
7. **`content_items`**: `document_id` (PK), `source_id` (FK), `raw_id` (FK), `concept_id` (FK), `canonical_url`, `title`, `summary`, `content_type`, `body_markdown` (`NULL` if `allow_storage = false`), `language` (`en`, `ta`, `bilingual`), `difficulty`, `extraction_method`, `extraction_version`, `ocr_confidence`, `quality_score`, `verification_status` (`pending`, `needs_review`, `approved`, `quarantined`, `rejected`), `dataset_eligible` (Boolean), `sha256_hash`, `version`, `search_tsv` (`TSVECTOR` indexed), `created_at`, `approved_at`, `approved_by`.
8. **`content_assets`**: `asset_id` (PK), `document_id` (FK), `asset_type` (`diagram`, `table`, `pdf_page`, `slide`, `video_frame`), `original_retained` (Boolean, default `false`), `source_ref_location` (page/slide/timestamp/bbox JSONB), `sha256_hash`, `storage_path`.
9. **`code_examples`**: `code_id` (PK), `document_id` (FK), `language` (`python`, `cpp`, `sql`, etc.), `code_text` (exact indentation & Unicode preserved), `ast_metadata` (JSONB), `syntax_valid` (Boolean).
10. **`equations`**: `equation_id` (PK), `document_id` (FK), `latex` (TEXT), `plain_text`, `ocr_confidence`, `verified` (Boolean).
11. **`diagrams`**: `diagram_id` (PK), `document_id` (FK), `diagram_type` (`algorithm_flowchart`, `logic_gate`, `uml`, `er`, `math_graph`, `network`, `state_machine`, `process`), `structured_json` (JSONB), `svg_path`, `uncertainty_notes`, `verified` (Boolean).
12. **`content_chunks`**: `chunk_id` (PK), `document_id` (FK), `chunk_index`, `chunk_text`, `token_count`, `language`, `is_metadata_only` (Boolean), `embedding` (`VECTOR(1024)` for `BAAI/bge-m3`, HNSW indexed).

### Group C: Taxonomy & Concept Graph
13. **`categories`**, **`subjects`**, **`topics`**, **`subtopics`**, **`lessons`**, **`concepts`**: Hierarchical tables with `name_en`, `name_ta`, `slug`, and descriptions.
14. **`content_topics`** (Join Table): Enables one `document_id` to map to multiple `(subject_id, topic_id, subtopic_id)` nodes.
15. **`content_relationships`**: `source_concept_id`, `target_concept_id`, `relation_type` (`prerequisite`, `related`, `part_of`, `contrasts_with`), `weight`.

### Group D: Specialized Source Tables (YouTube, GitHub, Instagram, Aptitude)
16. **`video_records`**: `video_id` (PK), `source_id` (FK), `playlist_id`, `channel_name`, `title`, `duration_seconds`, `language`, `caption_available`, `transcript_status` (`fetched`, `transcribed`, `transcript_unavailable`), `original_video_retained` (Boolean, default `false`).
17. **`transcript_segments`**: `segment_id` (PK), `video_id` (FK), `start_seconds`, `end_seconds`, `chapter_title`, `topic_id`, `transcript_text`, `visual_refs` (JSONB).
18. **`repositories`**: `repo_id` (PK), `source_id` (FK), `full_name`, `default_branch`, `commit_sha`, `license_spdx`, `languages` (JSONB), `last_synced_at`.
19. **`instagram_posts`** & **`instagram_post_slides`**: `post_id`, `source_id`, `post_url`, `post_type` (`carousel`, `single`), `caption`, `is_educational`, `slide_index`, `slide_type` (`notes`, `cheat_sheet`, `formula`, `code`, `interview_qa`, `thumbnail`, `promo`, `ad`), `decision` (`keep`, `reject`, `review`), `importance_score` (`0–100`), `ocr_confidence`, `original_image_retained` (Boolean, default `false`), `document_id` (FK).
20. **`question_bank`**, **`question_options`**, **`question_solutions`**: `question_id` (`APT-000001`), `subject`, `topic`, `subtopic`, `difficulty`, `question_text`, `options` (JSONB), `correct_answer`, `explanation`, `formula`, `exam_tags` (`TEXT[]`), `is_ai_generated` (Boolean), `license_status`, `source_url`, `verification_status`.

### Group E: Quality, Lineage, Storage & AI Datasets
21. **`duplicate_groups`**: `group_id`, `canonical_document_id`, `duplicate_document_id`, `match_type` (`exact_hash`, `normalized`, `semantic`, `code`, `formula`), `similarity_score`, `has_conflict` (Boolean).
22. **`quality_reviews`**: `review_id`, `document_id`, `reviewer_id`, `decision`, `conflict_notes`, `reviewed_at`.
23. **`data_lineage`**: Immutable step-by-step provenance (`lineage_id`, `document_id`, `stage`, `input_hash`, `output_hash`, `agent_or_worker`, `timestamp`).
24. **`dataset_versions`** & **`dataset_records`**: Versioned JSONL exports (`train`, `validation`, `test`), `concept_group_id` (for anti-leakage verification), `task_type`, `language`, `permission_verified`.
25. **`model_evaluations`**: `eval_id`, `model_or_rag_version`, `dataset_version_id`, `accuracy`, `citation_faithfulness`, `hallucination_rate`, `tamil_score`, `report_path`, `evaluated_at`.
26. **`storage_metrics`**: `metric_id`, `source_id`, `discovered_urls`, `approved_urls`, `actual_disk_bytes`, `projected_disk_bytes`, `duplicate_rate`, `rejected_asset_rate`, `measured_at`.
27. **`audit_logs`** & **`users`**: Immutable admin/takedown audit trail + RBAC users (`super_admin`, `data_admin`, `reviewer`, `analyst`).
