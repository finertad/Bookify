#!/usr/bin/env python3
"""Word count utility for Bookify manuscripts.

Counts words per chapter, per section, and total.
Outputs both human-readable table and JSON statistics.

Usage:
    python3 tools/word_count.py                          # Scan all chapters
    python3 tools/word_count.py manuscript/chapters/      # Scan specific directory
    python3 tools/word_count.py manuscript/chapters/chapter-01.md  # Single file
    python3 tools/word_count.py --json                   # JSON output only
"""

import json
import os
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
CHAPTERS_DIR = PROJECT_DIR / "manuscript" / "chapters"
OUTPUT_DIR = PROJECT_DIR / "manuscript" / "output"


def count_words(filepath):
    """Count words in a markdown file, excluding headings markup."""
    try:
        text = Path(filepath).read_text(encoding="utf-8")
    except FileNotFoundError:
        return 0
    words = 0
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            stripped = stripped.lstrip("#").strip()
        if stripped == "---":
            continue
        words += len(stripped.split())
    return words


def scan_chapters(target_path):
    """Scan chapters and return word count data."""
    target = Path(target_path)
    results = []

    if target.is_file():
        wc = count_words(target)
        results.append({"file": target.name, "path": str(target), "words": wc})
    elif target.is_dir():
        chapter_files = sorted(target.glob("chapter-*.md"))
        for f in chapter_files:
            wc = count_words(f)
            results.append({"file": f.name, "path": str(f), "words": wc})
    else:
        print(f"Error: {target} does not exist", file=sys.stderr)
        sys.exit(1)

    return results


def print_table(results):
    """Print human-readable word count table."""
    if not results:
        print("No chapter files found.")
        return

    max_name = max(len(r["file"]) for r in results)
    header = f"{'Chapter':<{max_name}}  {'Words':>8}"
    print(header)
    print("-" * len(header))

    total = 0
    for r in results:
        print(f"{r['file']:<{max_name}}  {r['words']:>8,}")
        total += r["words"]

    print("-" * len(header))
    print(f"{'TOTAL':<{max_name}}  {total:>8,}")
    print(f"{'AVERAGE':<{max_name}}  {total // max(len(results), 1):>8,}")
    print(f"\n{len(results)} chapters, {total:,} words total")


def save_json(results):
    """Save statistics as JSON."""
    total = sum(r["words"] for r in results)
    stats = {
        "chapter_count": len(results),
        "total_words": total,
        "average_words": total // max(len(results), 1),
        "min_words": min((r["words"] for r in results), default=0),
        "max_words": max((r["words"] for r in results), default=0),
        "chapters": results,
    }

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / "statistics.json"
    output_path.write_text(json.dumps(stats, indent=2), encoding="utf-8")
    return stats


def main():
    args = sys.argv[1:]
    json_only = "--json" in args
    args = [a for a in args if a != "--json"]

    if "--help" in args or "-h" in args:
        print(__doc__)
        sys.exit(0)

    target = Path(args[0]) if args else CHAPTERS_DIR

    if not target.exists():
        print(f"No chapters found at {target}")
        print("Run the chapter-writer agents first to create chapter files.")
        sys.exit(0)

    results = scan_chapters(target)
    stats = save_json(results)

    if json_only:
        print(json.dumps(stats, indent=2))
    else:
        print_table(results)
        print(f"\nStatistics saved to {OUTPUT_DIR / 'statistics.json'}")


if __name__ == "__main__":
    main()
