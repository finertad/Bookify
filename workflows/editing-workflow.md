# Editing Workflow

## Objective
Review the complete manuscript for consistency, quality, and flow. Make targeted improvements while preserving the author's voice.

## Required Inputs
- `manuscript/book-brief.md` - Voice and tone reference
- `manuscript/book-outline.md` - Structural reference
- `manuscript/chapters/` - All chapter files

## The Four Editing Passes

### Pass 1: Continuity
**Focus**: Facts, names, timelines, descriptions stay consistent across chapters

**Fiction checks:**
- Character names spelled consistently
- Physical descriptions don't change (eye color, height, etc.)
- Timeline is logical (no impossible sequences)
- Setting details match across scenes
- Character knowledge is consistent (don't know things they shouldn't)

**Non-fiction checks:**
- Terminology is consistent (don't switch between synonyms for key concepts)
- Claims don't contradict between chapters
- Data referenced in multiple places is consistent
- Cross-references are accurate ("as discussed in Chapter 3")

### Pass 2: Voice & Tone
**Focus**: The writing feels like it came from one author with one consistent voice

**Check against the brief:**
- Vocabulary level stays consistent (no sudden shifts to academic or casual)
- Sentence complexity matches the target audience
- Tone matches throughout (doesn't switch from humorous to dry)
- POV is maintained correctly (fiction)
- Author's unique voice comes through

### Pass 3: Structure & Pacing
**Focus**: The book flows well as a whole, not just individual chapters

**Check:**
- Each chapter opening hooks the reader
- No two slow/dense chapters in a row
- Transitions between chapters feel natural
- The overall arc builds properly
- Chapter lengths are reasonably balanced (no chapter 3x longer than others)
- Key themes from the outline appear where planned

### Pass 4: Line Editing
**Focus**: Prose quality at the sentence level

**Fix:**
- Unnecessary adverbs ("she said quietly" → "she whispered")
- Passive voice where active is stronger
- Repeated words or phrases (within paragraphs and across chapters)
- Bloated sentences that can be tightened
- Unclear passages that need simplification
- Weak verbs ("was going" → "went")

## Editing Rules

### Do Fix Directly
- Typos and grammar errors
- Redundant words and phrases
- Passive voice → active voice (where it improves)
- Minor word choice improvements
- Inconsistent formatting

### Do NOT Fix (Flag for Review Instead)
- Structural changes (moving sections between chapters)
- Significant content additions or deletions
- Voice changes that might override the author's style
- Subjective quality issues ("this metaphor doesn't work for me")
- Anything that requires understanding the author's intent

## Fact-Checking Integration

For non-fiction manuscripts, the fact-checker agent runs as a separate phase.
The editor should:
- Note any claims that seem suspicious ("this stat feels outdated")
- Flag these in editorial notes for the fact-checker
- Do NOT attempt to verify facts during editing

## Output
- Revised chapter files (via Edit tool - surgical changes only)
- `manuscript/editorial-notes.md` with all findings organized by chapter

## Post-Editing Validation
```bash
python3 tools/word_count.py        # Verify word counts haven't changed dramatically
python3 tools/progress_tracker.py  # Full status check
```

## Common Pitfalls
- **Over-editing**: Don't homogenize the prose. Preserve the author's quirks.
- **Scope creep**: This is editing, not rewriting. Keep changes targeted.
- **Style imposition**: The brief defines the voice, not the editor's preferences.
- **Missing context**: Always read ALL chapters before editing any. You need the full picture.
