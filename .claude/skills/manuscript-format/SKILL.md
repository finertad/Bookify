---
name: manuscript-format
description: Provides manuscript formatting standards for markdown-based book manuscripts. Covers chapter file structure, heading hierarchy, front matter, back matter, and compilation conventions. Load this when formatting or compiling manuscripts.
---

# Manuscript Formatting Standards

Reference this guide when creating chapter files, front/back matter, or compiling the final manuscript.

## Chapter File Format

Each chapter is a standalone markdown file: `manuscript/chapters/chapter-NN.md`

```markdown
# Chapter N: Title

Opening paragraph hooks the reader...

Body text with consistent formatting throughout.

---

Scene break indicated by horizontal rule.

New scene continues here.

## Section Heading (Non-Fiction Only)

Subsection content for non-fiction chapters that need internal structure.
```

### Rules
- `#` (H1) = Chapter title only. One per file.
- `##` (H2) = Major sections within a chapter (non-fiction primarily)
- `###` (H3) = Subsections. Never go deeper than H3.
- Scene breaks: `---` (horizontal rule) on its own line with blank lines above and below
- No metadata or frontmatter in chapter files - keep them pure prose

## File Naming

| Type | Pattern | Example |
|------|---------|---------|
| Chapters | `chapter-NN.md` (zero-padded) | `chapter-01.md`, `chapter-12.md` |
| Front matter | `front-matter/filename.md` | `front-matter/title.md` |
| Back matter | `back-matter/filename.md` | `back-matter/acknowledgments.md` |

## Front Matter Files

### title.md
```markdown
# [Book Title]

## [Subtitle if applicable]

By [Author Name]
```

### copyright.md
```markdown
Copyright [Year] [Author Name]. All rights reserved.
```

### dedication.md
```markdown
*For [dedication text]*
```

## Back Matter Files

### acknowledgments.md
```markdown
# Acknowledgments

[Acknowledgment text]
```

### about-author.md
```markdown
# About the Author

[Author bio]
```

## Compiled Manuscript Structure

The final `manuscript/output/manuscript-full.md` assembles files in this order:

1. Front matter (title, copyright, dedication)
2. Table of contents (auto-generated from chapter titles)
3. Chapters in order (chapter-01 through chapter-NN)
4. Back matter (acknowledgments, about author)

### Separator Between Sections
Use three blank lines + horizontal rule + blank line between major sections.

## Markdown Conventions

| Element | Syntax | Usage |
|---------|--------|-------|
| Emphasis | `*italics*` | Internal thoughts, foreign words, titles |
| Strong | `**bold**` | Non-fiction callouts only. Rare in fiction. |
| Blockquote | `> text` | Epigraphs, pull quotes, letters within narrative |
| Footnotes | `[^1]` | Non-fiction references and citations |
| Lists | `- item` | Non-fiction supporting points. Avoid in fiction. |

## Word Count Targets

Include expected range in the outline. General guidelines:

| Genre | Chapter Length | Total Book |
|-------|---------------|------------|
| Literary fiction | 3,000-5,000 | 70,000-100,000 |
| Commercial fiction | 2,000-4,000 | 60,000-90,000 |
| Thriller/Mystery | 2,000-3,500 | 70,000-90,000 |
| Self-help/Business | 3,000-5,000 | 40,000-60,000 |
| Memoir | 3,000-5,000 | 60,000-80,000 |
| Science/Technology | 4,000-7,000 | 50,000-80,000 |
