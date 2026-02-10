#!/usr/bin/env python3
"""Track manuscript completion progress.

Checks existence and word counts of all manuscript artifacts to produce
a status dashboard.

Usage:
    python3 tools/progress_tracker.py
"""

import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
MANUSCRIPT_DIR = PROJECT_DIR / "manuscript"


def check_file(path, label):
    """Check if a file exists and count its words."""
    if path.exists():
        words = len(path.read_text(encoding="utf-8").split())
        return {"label": label, "status": "done", "words": words, "path": str(path.relative_to(PROJECT_DIR))}
    return {"label": label, "status": "missing", "words": 0, "path": str(path.relative_to(PROJECT_DIR))}


def count_chapters():
    """Count completed chapters and their words."""
    chapters_dir = MANUSCRIPT_DIR / "chapters"
    if not chapters_dir.exists():
        return [], 0, 0

    files = sorted(chapters_dir.glob("chapter-*.md"))
    total_words = 0
    chapters = []
    for f in files:
        words = len(f.read_text(encoding="utf-8").split())
        total_words += words
        chapters.append({"file": f.name, "words": words})
    return chapters, len(files), total_words


def main():
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        sys.exit(0)

    print("=" * 55)
    print("  BOOKIFY - Manuscript Progress")
    print("=" * 55)
    print()

    # Phase 1: Discovery
    brief = check_file(MANUSCRIPT_DIR / "book-brief.md", "Book Brief")
    research = check_file(MANUSCRIPT_DIR / "research-notes.md", "Research Notes")
    outline = check_file(MANUSCRIPT_DIR / "book-outline.md", "Book Outline")

    print("Phase 1: Discovery")
    for item in [brief, research, outline]:
        icon = "+" if item["status"] == "done" else "-"
        words = f"({item['words']:,} words)" if item["status"] == "done" else "(not started)"
        print(f"  [{icon}] {item['label']:<20} {words}")
    print()

    # Phase 2: Writing
    chapters, ch_count, ch_words = count_chapters()
    print("Phase 2: Writing")
    if chapters:
        for ch in chapters:
            print(f"  [+] {ch['file']:<25} ({ch['words']:,} words)")
        print(f"      Total: {ch_count} chapters, {ch_words:,} words")
    else:
        print("  [-] No chapters written yet")
    print()

    # Phase 3: Editing
    editorial = check_file(MANUSCRIPT_DIR / "editorial-notes.md", "Editorial Notes")
    factcheck = check_file(MANUSCRIPT_DIR / "fact-check-report.md", "Fact-Check Report")

    print("Phase 3: Editing")
    for item in [editorial, factcheck]:
        icon = "+" if item["status"] == "done" else "-"
        words = f"({item['words']:,} words)" if item["status"] == "done" else "(not started)"
        print(f"  [{icon}] {item['label']:<20} {words}")
    print()

    # Phase 4: Compilation
    compiled = check_file(MANUSCRIPT_DIR / "output" / "manuscript-full.md", "Final Manuscript")

    print("Phase 4: Compilation")
    icon = "+" if compiled["status"] == "done" else "-"
    words = f"({compiled['words']:,} words)" if compiled["status"] == "done" else "(not started)"
    print(f"  [{icon}] {compiled['label']:<20} {words}")
    print()

    # Summary
    all_items = [brief, research, outline, editorial, compiled]
    done_count = sum(1 for i in all_items if i["status"] == "done") + ch_count
    total_count = len(all_items) + max(ch_count, 1)
    pct = int((done_count / total_count) * 100) if total_count > 0 else 0

    print("=" * 55)
    print(f"  Progress: {done_count}/{total_count} artifacts ({pct}%)")
    print("=" * 55)


if __name__ == "__main__":
    main()
