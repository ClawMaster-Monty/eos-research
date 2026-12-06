#!/usr/bin/env python3
"""Report funding and geography coverage across EOS Research source registries.

Every brief has a sidecar research/<slug>.sources.json. Those written before
2026-12-06 carry no funder or country fields. This tool does not fail a build:
it produces the backfill list, per registry and per source, so nobody has to
guess how much provenance work is outstanding.

Usage:
    python tools/funding_audit.py research/
    python tools/funding_audit.py research/ --missing     # list the sources that lack fields
"""
import argparse
import glob
import json
import os
import sys

FIELDS = ("funding", "funder_role", "independence_check", "registry_country")


def audit_file(path, show_missing):
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        print(f"  unreadable: {e}")
        return (0, 0)
    sources = data.get("sources") or []
    if not isinstance(sources, list):
        return (0, 0)
    have = [s for s in sources if all(s.get(f) for f in FIELDS)]
    gaps = {}
    for f in FIELDS:
        gaps[f] = sum(1 for s in sources if not s.get(f))
    print(f"  sources {len(sources):>3} | fully attributed {len(have):>3} "
          f"({(len(have)/len(sources)*100 if sources else 0):.0f}%)")
    for f in FIELDS:
        if gaps[f]:
            print(f"    missing {f}: {gaps[f]}")
    if show_missing:
        for s in sources:
            lacking = [f for f in FIELDS if not s.get(f)]
            if lacking:
                ident = s.get("doi") or s.get("pmid") or s.get("reference_id") or "?"
                print(f"      [{s.get('citation','?')}] {str(ident):<32} lacks {', '.join(lacking)}")
    return (len(sources), len(have))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?", default="research/")
    ap.add_argument("--missing", action="store_true")
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(args.path, "*.sources.json")))
    if not files:
        sys.exit(f"no *.sources.json under {args.path}")

    total = attributed = 0
    for path in files:
        print(f"\n{os.path.basename(path)}")
        t, a = audit_file(path, args.missing)
        total += t
        attributed += a

    pct = (attributed / total * 100) if total else 0
    print(f"\nTOTAL: {attributed}/{total} sources carry all four provenance fields ({pct:.0f}%)")
    print("Fields: " + ", ".join(FIELDS))
    print("Rule: label the funder and its role, do not exclude the study. "
          "See research/SOURCE_VERIFICATION.md")


if __name__ == "__main__":
    main()
