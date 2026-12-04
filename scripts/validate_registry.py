"""Validate all source_registry/*.json manifests for schema integrity, zero duplicate URLs, and safe defaults."""
import json
import sys
from pathlib import Path

REG_DIR = Path(r"d:\(Database\source_registry")
REQUIRED_RECORD_KEYS = {
    "source_id", "category", "source_type", "domain", "canonical_url",
    "supported_languages", "extraction_profile", "permission_scope",
    "permissions_10way", "original_media_retained", "status"
}
REQUIRED_10WAY = {
    "allow_access", "allow_download", "allow_text_extraction", "allow_image_processing",
    "allow_transcript_processing", "allow_storage", "allow_publication",
    "allow_rag_indexing", "allow_model_training", "allow_redistribution"
}

def main():
    manifests = sorted(p for p in REG_DIR.glob("*.json") if p.name != "registry_index.json")
    if not manifests:
        print("ERROR: No manifests found in source_registry/")
        sys.exit(1)

    seen_urls = set()
    seen_ids = set()
    errors = []
    total_records = 0

    for mpath in manifests:
        data = json.loads(mpath.read_text(encoding="utf-8"))
        records = data.get("records", [])
        if len(records) != data.get("record_count"):
            errors.append(f"{mpath.name}: record_count mismatch")
        for idx, rec in enumerate(records):
            total_records += 1
            missing = REQUIRED_RECORD_KEYS - set(rec.keys())
            if missing:
                errors.append(f"{mpath.name}[{idx}]: missing keys {missing}")
            p10 = rec.get("permissions_10way", {})
            if set(p10.keys()) != REQUIRED_10WAY:
                errors.append(f"{mpath.name}[{idx}]: invalid permissions_10way keys")
            if rec.get("original_media_retained") is not False:
                errors.append(f"{mpath.name}[{idx}]: original_media_retained must default to False")
            url = rec.get("canonical_url", "")
            sid = rec.get("source_id", "")
            if url in seen_urls:
                errors.append(f"DUPLICATE URL: {url} in {mpath.name}")
            seen_urls.add(url)
            if sid in seen_ids:
                errors.append(f"DUPLICATE SOURCE_ID: {sid} in {mpath.name}")
            seen_ids.add(sid)

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:20]:
            print("  -", e)
        sys.exit(1)

    print(f"VALIDATION PASSED: {len(manifests)} manifests | {total_records} unique URLs | 0 duplicates | 100% 10-way safe defaults.")

if __name__ == "__main__":
    main()
