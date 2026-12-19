#!/usr/bin/env python3
"""Vault frontmatter validator & repair tool.

Validates every intelligence node's YAML frontmatter against
schema/node.schema.json plus semantic rules:

  * sentinel strings ("None", "N/A", "null", "unknown") are errors
  * future-dated timestamps (published_at, *_seen, last_checked) are errors
  * year/published_at mismatch > 1 year is a warning
  * duplicate resource_id is a warning
  * ultra-rare tags (frequency < threshold) are noise candidates

Use --fix to repair the mechanical issues in place:
  * sentinels -> typed null / empty list
  * year inferred from published_at or arXiv id in source_url
  * future published_at replaced by arXiv-derived date when inferable, else nulled
  * tags lowercased, de-duplicated, noise tags dropped
  * status recomputed from last_checked age + health_score (lifecycle)

Exit code 1 when --fail-on-errors and any error-level violation exists.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schema" / "node.schema.json"
NOISE_TAG_FILE = ROOT / "schema" / "noisy-tags.txt"

DEFAULT_NODE_DIRS = ["ai", "intelligence", "learning-paths", "maps", "skills", "web-development", "examples"]
DATE_FIELDS = ("published_at", "collected_at", "first_seen", "last_seen", "last_checked")
ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4})\.(\d{4,5})", re.IGNORECASE)
SENTINELS = {"none", "n/a", "na", "null", "unknown", "tbd", ""}

try:
    import jsonschema
    HAVE_JSONSCHEMA = True
except ImportError:
    HAVE_JSONSCHEMA = False


def parse_frontmatter(text: str):
    """Return (meta_dict_or_None, body, raw_frontmatter_or_None)."""
    if not text.startswith("---"):
        return None, text, None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, text, None
    try:
        meta = yaml.safe_load(parts[1])
    except yaml.YAMLError:
        return None, text, parts[1]
    if not isinstance(meta, dict):
        return None, text, parts[1]
    return meta, parts[2], parts[1]


def iter_nodes(root: Path, dirs: list[str]):
    for d in dirs:
        base = root / d
        if not base.is_dir():
            continue
        yield from sorted(base.rglob("*.md"))


def is_sentinel(value) -> bool:
    if isinstance(value, str):
        return value.strip().lower() in SENTINELS
    return False


def find_sentinels(meta: dict, prefix=""):
    out = []
    for k, v in meta.items():
        if is_sentinel(v):
            out.append(f"{prefix}{k}")
        elif isinstance(v, list):
            for i, item in enumerate(v):
                if is_sentinel(item):
                    out.append(f"{prefix}{k}[{i}]")
        elif isinstance(v, dict):
            out.extend(find_sentinels(v, f"{prefix}{k}."))
    return out


def parse_dt(value):
    if not isinstance(value, str):
        return None
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def arxiv_month(source_url):
    m = ARXIV_RE.search(source_url or "")
    if not m:
        return None
    yy, mm = int(m.group(1)), int(m.group(2))
    if mm > 12:
        return None
    year = 2000 + yy
    return dt.datetime(year, mm, 1, tzinfo=dt.timezone.utc)


def lifecycle_status(meta: dict, now: dt.datetime):
    """active -> degraded -> archived driven by last_checked age + health_score."""
    last_checked = parse_dt(meta.get("last_checked")) or parse_dt(meta.get("last_seen"))
    health = meta.get("health_score")
    if last_checked is None:
        return "degraded"
    age_days = (now - last_checked).days
    if age_days > 120:
        return "archived"
    if age_days > 45 or (isinstance(health, (int, float)) and health < 40):
        return "degraded"
    return "active"


def validate_file(path: Path, schema=None, tag_freq=None, now=None, strict_tags=False):
    violations = []  # (level, code, detail)
    text = path.read_text(encoding="utf-8", errors="replace")
    meta, _, raw = parse_frontmatter(text)
    rel = path.relative_to(ROOT.parent if ROOT.name == "vybe-intelligence-vault" else ROOT).as_posix()
    try:
        rel = path.relative_to(ROOT).as_posix()
    except ValueError:
        rel = str(path)
    if meta is None:
        violations.append(("error", "missing_frontmatter", "no parseable YAML frontmatter"))
        return rel, violations, None
    if HAVE_JSONSCHEMA and schema is not None:
        try:
            errs = jsonschema.Draft202012Validator(schema).iter_errors(meta)
            for e in errs:
                violations.append(("error", "schema", f"{'/'.join(map(str, e.path)) or '$'}: {e.message[:160]}"))
        except Exception as exc:
            violations.append(("warn", "schema_load", str(exc)[:160]))
    for field in find_sentinels(meta):
        violations.append(("error", "sentinel_string", f"{field} contains a sentinel (None/N/A/null/unknown)"))
    for field in DATE_FIELDS:
        value = meta.get(field)
        parsed = parse_dt(value)
        if parsed is None:
            continue
        if parsed > now + dt.timedelta(hours=24):
            violations.append(("error", "future_date", f"{field}={value} is in the future"))
    year, pub = meta.get("year"), parse_dt(meta.get("published_at"))
    if pub and isinstance(year, int) and abs(pub.year - year) > 1:
        violations.append(("warn", "year_mismatch", f"year={year} but published_at year={pub.year}"))
    tags = meta.get("tags") or []
    if tag_freq is not None and not strict_tags:
        noisy = [t for t in tags if tag_freq.get(t, 0) < 3 and t not in ALLOWED_TAGS]
        if noisy:
            violations.append(("warn", "tag_noise", f"rare tags: {', '.join(noisy)}"))
    elif strict_tags and tag_freq is not None:
        noisy = [t for t in tags if tag_freq.get(t, 0) < 3 and t not in ALLOWED_TAGS]
        if noisy:
            violations.append(("error", "tag_noise", f"rare tags: {', '.join(noisy)}"))
    return rel, violations, meta


ALLOWED_TAGS = set()


def fix_file(path: Path, meta: dict, body: str, raw: str, now: dt.datetime, tag_freq=None):
    """Apply mechanical repairs; return (new_meta, changed: bool)."""
    changed = False
    # 1. sentinels -> null
    for k in list(meta.keys()):
        if is_sentinel(meta[k]):
            meta[k] = None
            changed = True
    if isinstance(meta.get("authors"), list):
        cleaned = [a for a in meta["authors"] if isinstance(a, str) and a.strip() and not is_sentinel(a)]
        if len(cleaned) != len(meta["authors"]):
            meta["authors"] = cleaned
            changed = True
    # 2. year inference
    if meta.get("year", None) is None or is_sentinel(meta.get("year")):
        pub = parse_dt(meta.get("published_at"))
        derived = pub.year if pub else arxiv_month(meta.get("source_url"))
        derived_year = derived.year if derived else None
        if derived_year:
            meta["year"] = derived_year
            changed = True
        elif "year" in meta:
            meta["year"] = None
            changed = True
    # 3. future published_at
    pub = parse_dt(meta.get("published_at"))
    if pub and pub > now + dt.timedelta(hours=24):
        derived = arxiv_month(meta.get("source_url"))
        if derived:
            meta["published_at"] = derived.isoformat()
        else:
            meta["published_at"] = None
        changed = True
    # 4. tag hygiene
    tags = meta.get("tags") or []
    if isinstance(tags, list):
        norm = []
        seen = set()
        for t in tags:
            if not isinstance(t, str):
                continue
            t = t.strip().lower().replace(" ", "_")
            t = re.sub(r"[^a-z0-9_-]", "", t)
            if not t or t in seen:
                continue
            if tag_freq is not None and tag_freq.get(t, 0) < 3 and t not in ALLOWED_TAGS and t not in NOISE_TAGS:
                continue  # drop noise tag
            seen.add(t)
            norm.append(t)
        if norm != tags:
            meta["tags"] = norm
            changed = True
    # 5. lifecycle status
    expected = lifecycle_status(meta, now)
    if meta.get("status") != expected:
        meta["status"] = expected
        changed = True
    return meta, changed


NOISE_TAGS = set()


def load_noise_tags():
    if NOISE_TAG_FILE.exists():
        return {line.strip().lower() for line in NOISE_TAG_FILE.read_text().splitlines() if line.strip() and not line.startswith("#")}
    return set()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=None, help="vault repo root (default: parent of scripts/)")
    ap.add_argument("--dirs", default=",".join(DEFAULT_NODE_DIRS), help="comma separated node dirs")
    ap.add_argument("--fix", action="store_true", help="repair files in place")
    ap.add_argument("--fail-on-errors", action="store_true")
    ap.add_argument("--strict-tags", action="store_true")
    ap.add_argument("--report", default=None, help="write JSON report to this path")
    ap.add_argument("--limit", type=int, default=0, help="only check first N files (debug)")
    args = ap.parse_args(argv)

    global ROOT, NOISE_TAGS
    if args.root:
        ROOT = Path(args.root).resolve()
    NOISE_TAGS = load_noise_tags()
    schema = None
    if SCHEMA_PATH.exists():
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))

    now = dt.datetime.now(dt.timezone.utc)
    dirs = args.dirs.split(",")
    paths = list(iter_nodes(ROOT, dirs))
    if args.limit:
        paths = paths[: args.limit]

    # first pass: tag frequency (cheap, frontmatter only)
    tag_freq = {}
    for p in paths:
        meta, _, _ = parse_frontmatter(p.read_text(encoding="utf-8", errors="replace"))
        if isinstance(meta, dict):
            for t in meta.get("tags") or []:
                if isinstance(t, str):
                    tag_freq[t.lower()] = tag_freq.get(t.lower(), 0) + 1

    seen_ids = {}
    report = {"generated_at": now.isoformat(), "files_checked": len(paths), "errors": 0, "warnings": 0, "fixed": 0, "findings": []}
    for p in paths:
        rel, violations, meta = validate_file(p, schema, tag_freq, now, args.strict_tags)
        if meta is not None:
            rid = meta.get("resource_id")
            if rid:
                if rid in seen_ids:
                    violations.append(("warn", "duplicate_resource_id", f"also at {seen_ids[rid]}"))
                else:
                    seen_ids[rid] = rel
        fixed = False
        if args.fix and meta is not None and violations:
            meta, fixed = fix_file(p, meta, None, None, now, tag_freq)
            if fixed:
                # re-serialize preserving order of original keys
                out = "---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, default_flow_style=False) + "---\n"
                # body: reuse original file minus old frontmatter
                text = p.read_text(encoding="utf-8", errors="replace")
                parts = text.split("---", 2)
                body = parts[2] if len(parts) >= 3 else text
                p.write_text(out + body, encoding="utf-8")
                report["fixed"] += 1
        for level, code, detail in violations:
            report["errors" if level == "error" else "warnings"] += 1
            report["findings"].append({"file": rel, "level": level, "code": code, "detail": detail})

    if args.report:
        Path(args.report).write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"checked {report['files_checked']} files | errors={report['errors']} warnings={report['warnings']} fixed={report['fixed']}")
    if args.fail_on_errors and report["errors"]:
        sys.exit(1)
    return 0


if __name__ == "__main__":
    sys.exit(main())

