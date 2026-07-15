#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
import json, re, sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REQUIRED = [
    "index.html", "methodology.html", "contribute.html", "404.html",
    "china/index.html", "united-states/index.html", "united-kingdom/index.html",
    "france/index.html", "japan/index.html", "russia/index.html",
]
EXPECTED = {
    "china/index.html": ("dbData", 343),
    "united-states/index.html": ("data", 47),
    "united-kingdom/index.html": ("data", 64),
    "france/index.html": ("data", 46),
    "japan/index.html": ("data", 44),
    "russia/index.html": ("data", 34),
}

errors=[]
for rel in REQUIRED:
    p=DOCS/rel
    if not p.exists(): errors.append(f"missing: docs/{rel}")
    elif p.stat().st_size == 0: errors.append(f"empty: docs/{rel}")

for rel,(element_id,count) in EXPECTED.items():
    p=DOCS/rel
    if not p.exists(): continue
    text=p.read_text(encoding="utf-8")
    pattern=rf'<script[^>]*id=["\']{re.escape(element_id)}["\'][^>]*>(.*?)</script>'
    m=re.search(pattern,text,re.S|re.I)
    if not m:
        errors.append(f"data script #{element_id} not found: docs/{rel}")
        continue
    try: data=json.loads(m.group(1))
    except Exception as exc:
        errors.append(f"invalid embedded JSON: docs/{rel}: {exc}")
        continue
    if len(data)!=count: errors.append(f"unexpected record count: docs/{rel}: {len(data)} != {count}")

index=(DOCS/"index.html").read_text(encoding="utf-8") if (DOCS/"index.html").exists() else ""
for slug in EXPECTED:
    href="./"+slug.removesuffix("index.html")
    if href not in index: errors.append(f"homepage link missing: {href}")

if errors:
    print("Site validation failed:")
    for e in errors: print(" -",e)
    sys.exit(1)
print("Site validation passed: 6 databases, 578 records, required pages present.")
