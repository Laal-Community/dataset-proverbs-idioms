#!/usr/bin/env python3
"""Validate the proverbs and idioms dataset.

Checks the public API file, the manifest and the paged chunks: required fields,
allowed values, ID scheme, source references and duplicates.

Usage: python3 scripts/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = ROOT / "api" / "proverbs-idioms"
MANIFEST = ROOT / "api" / "manifest.json"
LANGS = {"fa", "ps"}
KINDS = {"proverb", "idiom"}
STATUSES = {"sourced", "needs-review"}
ID_RE = re.compile(r"^pi-\d{4,}$")
ARABIC = re.compile(r"[\u0600-\u06FF]")
errors = []


def norm(text):
    text = text.replace("ي", "ی").replace("ك", "ک").replace("ۀ", "ه")
    return re.sub(r"[\s\u200c\u200f،,.\-ـ«»!؟?]", "", text)


def main():
    data = json.loads(API.read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = data["entries"]
    source_ids = {s["id"] for s in data["sources"]}
    if data["count"] != len(entries):
        errors.append("count does not match entries")
    ids, texts = set(), set()
    for e in entries:
        eid = e.get("id", "?")
        if not ID_RE.match(eid) or eid in ids:
            errors.append(f"{eid}: bad or duplicate id")
        ids.add(eid)
        if e.get("lang") not in LANGS:
            errors.append(f"{eid}: unknown lang")
        if e.get("kind") not in KINDS:
            errors.append(f"{eid}: unknown kind")
        if e.get("status") not in STATUSES:
            errors.append(f"{eid}: unknown status")
        if not ARABIC.search(e.get("text", "")):
            errors.append(f"{eid}: text missing or not in Arabic script")
        meaning = e.get("meaning") or {}
        if not ARABIC.search(meaning.get("fa", "")) or not meaning.get("en"):
            errors.append(f"{eid}: meaning.fa or meaning.en missing")
        key = (e.get("lang"), norm(e.get("text", "")))
        if key in texts:
            errors.append(f"{eid}: duplicate text")
        texts.add(key)
        if not e.get("sources"):
            errors.append(f"{eid}: no sources")
        for s in e.get("sources") or []:
            if s not in source_ids:
                errors.append(f"{eid}: unknown source {s}")
    chunked = []
    for page in manifest["pages"]:
        chunk = json.loads((ROOT / page["url"]).read_text(encoding="utf-8"))
        if len(chunk) != page["count"]:
            errors.append(f"{page['url']}: count mismatch")
        chunked.extend(chunk)
    if chunked != entries or manifest["count"] != len(entries):
        errors.append("manifest or chunks do not match the API file")
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print(f"OK: {len(entries)} entries, {len(manifest['pages'])} pages")


if __name__ == "__main__":
    main()
