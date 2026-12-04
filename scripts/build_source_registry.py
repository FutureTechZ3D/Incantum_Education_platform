"""Parse all local .md link inventories + bookmarks HTML into deduplicated source_registry/*.json manifests."""
import re
import json
import hashlib
from pathlib import Path
from urllib.parse import urlparse, urlunparse
from datetime import datetime, timezone

ROOT = Path(r"d:\(Database")
REG_DIR = ROOT / "source_registry"
REG_DIR.mkdir(parents=True, exist_ok=True)

URL_RE = re.compile(r'https?://[^\s\)\]\>\"\'`<>]+')

def canonicalize(url: str) -> str:
    url = url.strip().rstrip(".,;:")
    p = urlparse(url)
    scheme = p.scheme.lower()
    netloc = p.netloc.lower()
    path = p.path.rstrip("/") or "/"
    # Preserve query for YouTube watch/playlist URLs; strip UTM/pp tracking params
    query = p.query
    if query:
        parts = [kv for kv in query.split("&") if kv and not kv.lower().startswith(("utm_", "pp=", "sbp="))]
        query = "&".join(parts)
    return urlunparse((scheme, netloc, path, "", query, ""))

def domain_of(url: str) -> str:
    return urlparse(url).netloc.lower().replace("www.", "")

SOURCES_CONFIG = [
    ("programming_websites.json", ROOT / "Programming websites.md", "programming", "website", "html_tutorial", ["en"], False),
    ("aptitude_websites.json", ROOT / "aptitude websites.md", "aptitude_reasoning", "website", "html_mcq", ["en"], False),
    ("youtube_playlists.json", ROOT / "Youtube video.md", "youtube_education", "youtube", "youtube_transcript_first", ["en"], False),
    ("instagram_posts.json", ROOT / "instagram img.md", "instagram_education", "instagram", "instagram_slide_ocr", ["en"], False),
    ("notes_and_handbooks.json", ROOT / "notes link.md", "notes_docs", "notes", "notion_or_html", ["en"], False),
    ("github_repositories.json", ROOT / "github notes.md", "github_repos", "github", "github_api_ast", ["en", "ta"], False),
    ("video_course_platforms.json", ROOT / "education platform,.md", "video_courses", "website", "metadata_only", ["en"], True),
    ("dsa_visualizers.json", ROOT / "data structure visualization.md", "dsa_visualization", "website", "metadata_only", ["en"], True),
    ("local_bookmarks.json", ROOT / "idea" / "bookmarks_17_11_2026.html", "bookmarks_mixed", "mixed", "auto_routed", ["en", "ta"], False),
]

def main():
    seen_global = set()
    summary = {}
    now = datetime.now(timezone.utc).isoformat()

    for out_name, src_path, category, src_type, profile, langs, meta_only in SOURCES_CONFIG:
        if not src_path.exists():
            print(f"MISSING: {src_path}")
            continue
        txt = src_path.read_text(encoding="utf-8", errors="ignore")
        raw_urls = URL_RE.findall(txt)
        records = []
        skipped_dup = 0
        for raw in raw_urls:
            canon = canonicalize(raw)
            if not canon.startswith(("http://", "https://")) or canon in seen_global:
                skipped_dup += 1
                continue
            seen_global.add(canon)
            dom = domain_of(canon)
            uid = hashlib.sha256(canon.encode("utf-8")).hexdigest()[:12].upper()
            records.append({
                "source_id": f"SRC-{category[:4].upper()}-{uid}",
                "source_file": str(src_path.relative_to(ROOT)).replace("\\", "/"),
                "category": category,
                "source_type": src_type,
                "domain": dom,
                "canonical_url": canon,
                "supported_languages": langs,
                "extraction_profile": profile,
                "permission_scope": "metadata_only" if meta_only else "manual_review",
                "permissions_10way": {
                    "allow_access": False,
                    "allow_download": False,
                    "allow_text_extraction": False,
                    "allow_image_processing": False,
                    "allow_transcript_processing": False,
                    "allow_storage": False,
                    "allow_publication": False,
                    "allow_rag_indexing": False,
                    "allow_model_training": False,
                    "allow_redistribution": False,
                },
                "visual_prompt_conversion": src_type in ("instagram", "youtube", "website"),
                "original_media_retained": False,
                "status": "registered",
                "registered_at": now,
            })

        manifest = {
            "manifest_version": "1.0.0",
            "category": category,
            "source_file": str(src_path.relative_to(ROOT)).replace("\\", "/"),
            "generated_at": now,
            "record_count": len(records),
            "duplicates_removed": skipped_dup,
            "records": records,
        }
        (REG_DIR / out_name).write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        summary[out_name] = {"records": len(records), "duplicates_removed": skipped_dup}
        print(f"Wrote {out_name:30s} -> {len(records):4d} unique URLs ({skipped_dup} dupes skipped)")

    index_path = REG_DIR / "registry_index.json"
    index_path.write_text(json.dumps({
        "generated_at": now,
        "total_unique_urls": len(seen_global),
        "manifests": summary,
    }, indent=2), encoding="utf-8")
    print(f"TOTAL UNIQUE CANONICAL URLS REGISTERED: {len(seen_global)}")

if __name__ == "__main__":
    main()
