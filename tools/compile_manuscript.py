#!/usr/bin/env python3
"""Compile all manuscript components into a single markdown file.

Assembles front matter, chapters, and back matter in order.

Usage:
    python3 tools/compile_manuscript.py
    python3 tools/compile_manuscript.py --dry-run  # Preview structure without writing

Output:
    manuscript/output/manuscript-full.md
"""

import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
MANUSCRIPT_DIR = PROJECT_DIR / "manuscript"
OUTPUT_DIR = MANUSCRIPT_DIR / "output"
SECTION_BREAK = "\n\n\n---\n\n"


def read_file(path):
    """Read a file and return its content, or empty string if missing."""
    if path.exists():
        return path.read_text(encoding="utf-8").strip()
    return ""


def gather_front_matter():
    """Collect front matter files in order."""
    fm_dir = MANUSCRIPT_DIR / "front-matter"
    if not fm_dir.exists():
        return []

    order = ["title.md", "copyright.md", "dedication.md"]
    parts = []
    for name in order:
        content = read_file(fm_dir / name)
        if content:
            parts.append(content)

    # Include any other front matter files not in the standard order
    for f in sorted(fm_dir.glob("*.md")):
        if f.name not in order:
            content = read_file(f)
            if content:
                parts.append(content)

    return parts


def gather_chapters():
    """Collect chapter files in order."""
    chapters_dir = MANUSCRIPT_DIR / "chapters"
    if not chapters_dir.exists():
        return []

    files = sorted(chapters_dir.glob("chapter-*.md"))
    parts = []
    for f in files:
        content = read_file(f)
        if content:
            parts.append(content)
    return parts


def generate_toc(chapters):
    """Generate table of contents from chapter headings."""
    toc_lines = ["# Table of Contents", ""]
    for i, chapter_content in enumerate(chapters, 1):
        first_line = chapter_content.split("\n")[0].strip()
        title = first_line.lstrip("#").strip()
        toc_lines.append(f"{i}. {title}")
    return "\n".join(toc_lines)


def gather_back_matter():
    """Collect back matter files in order."""
    bm_dir = MANUSCRIPT_DIR / "back-matter"
    if not bm_dir.exists():
        return []

    order = ["acknowledgments.md", "about-author.md"]
    parts = []
    for name in order:
        content = read_file(bm_dir / name)
        if content:
            parts.append(content)

    for f in sorted(bm_dir.glob("*.md")):
        if f.name not in order:
            content = read_file(f)
            if content:
                parts.append(content)

    return parts


def compile_manuscript(dry_run=False):
    """Compile the full manuscript."""
    front_matter = gather_front_matter()
    chapters = gather_chapters()
    back_matter = gather_back_matter()

    if not chapters:
        print("Error: No chapter files found in manuscript/chapters/", file=sys.stderr)
        print("Run the chapter-writer agents first.", file=sys.stderr)
        sys.exit(1)

    # Build the manuscript
    sections = []

    if front_matter:
        sections.extend(front_matter)

    toc = generate_toc(chapters)
    sections.append(toc)

    sections.extend(chapters)

    if back_matter:
        sections.extend(back_matter)

    manuscript = SECTION_BREAK.join(sections)

    if dry_run:
        print("Manuscript structure:")
        print(f"  Front matter: {len(front_matter)} section(s)")
        print(f"  Table of contents: 1")
        print(f"  Chapters: {len(chapters)}")
        print(f"  Back matter: {len(back_matter)} section(s)")
        total_words = len(manuscript.split())
        print(f"\n  Total words: {total_words:,}")
        return

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / "manuscript-full.md"
    output_path.write_text(manuscript, encoding="utf-8")

    total_words = len(manuscript.split())
    print(f"Manuscript compiled: {output_path.relative_to(PROJECT_DIR)}")
    print(f"  {len(chapters)} chapters, {total_words:,} words")


def main():
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        sys.exit(0)

    dry_run = "--dry-run" in sys.argv
    compile_manuscript(dry_run=dry_run)


if __name__ == "__main__":
    main()
