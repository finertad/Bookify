#!/usr/bin/env python3
"""Validate that every chapter in the outline has a corresponding chapter file.

Parses book-outline.md for chapter references and checks manuscript/chapters/
for matching files.

Usage:
    python3 tools/validate_outline.py          # Check outline vs chapters
    python3 tools/validate_outline.py --quiet  # Exit code only (0=all present, 1=missing)

Exit codes:
    0 - All chapters present
    1 - One or more chapters missing
"""

import re
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTLINE_PATH = PROJECT_DIR / "manuscript" / "book-outline.md"
CHAPTERS_DIR = PROJECT_DIR / "manuscript" / "chapters"


def extract_chapter_numbers(outline_path):
    """Extract chapter numbers from the outline file.

    Looks for patterns like:
    - # Chapter 1: Title
    - ## Chapter 2: Title
    - **Chapter 3**: Description
    - Chapter 4:
    """
    if not outline_path.exists():
        return []

    text = outline_path.read_text(encoding="utf-8")
    pattern = r"[Cc]hapter\s+(\d+)"
    matches = re.findall(pattern, text)
    return sorted(set(int(m) for m in matches))


def find_written_chapters(chapters_dir):
    """Find chapter numbers that have been written."""
    if not chapters_dir.exists():
        return []

    pattern = re.compile(r"chapter-(\d+)\.md")
    numbers = []
    for f in chapters_dir.iterdir():
        match = pattern.match(f.name)
        if match:
            numbers.append(int(match.group(1)))
    return sorted(numbers)


def main():
    quiet = "--quiet" in sys.argv or "-q" in sys.argv

    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        sys.exit(0)

    if not OUTLINE_PATH.exists():
        if not quiet:
            print("No outline found at manuscript/book-outline.md")
            print("Run the book-architect agent first.")
        sys.exit(1)

    outline_chapters = extract_chapter_numbers(OUTLINE_PATH)
    written_chapters = find_written_chapters(CHAPTERS_DIR)

    if not outline_chapters:
        if not quiet:
            print("Warning: Could not extract chapter numbers from outline.")
            print("Ensure chapters are labeled like 'Chapter 1: Title'")
        sys.exit(1)

    missing = [n for n in outline_chapters if n not in written_chapters]
    extras = [n for n in written_chapters if n not in outline_chapters]
    complete = [n for n in outline_chapters if n in written_chapters]

    if not quiet:
        total = len(outline_chapters)
        done = len(complete)
        print(f"Outline: {total} chapters | Written: {done}/{total}")
        print()

        if complete:
            print(f"  Complete: {', '.join(f'Ch.{n}' for n in complete)}")
        if missing:
            print(f"  Missing:  {', '.join(f'Ch.{n}' for n in missing)}")
        if extras:
            print(f"  Extra:    {', '.join(f'Ch.{n}' for n in extras)}")

        if not missing:
            print("\nAll chapters accounted for.")
        else:
            print(f"\n{len(missing)} chapter(s) still need to be written.")

    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
