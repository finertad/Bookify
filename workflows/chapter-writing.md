# Chapter Writing Workflow

## Objective
Write individual book chapters that match the approved outline, hit word count targets, and maintain consistent voice and tone.

## Required Inputs
- `manuscript/book-brief.md` - Voice, tone, audience reference
- `manuscript/book-outline.md` - Chapter structure and beats (REQUIRED)

## Writing Modes

### Parallel Mode (Default for Non-Fiction)
- All chapters launch simultaneously via background tasks
- Each chapter-writer reads the outline and brief independently
- Best for: self-help, business, science, reference books
- Tradeoff: faster, but chapters may repeat similar examples

### Sequential Mode (Default for Fiction)
- Chapters written one at a time, in order
- Each writer reads the previous chapter for continuity
- Best for: novels, memoirs, narrative non-fiction
- Tradeoff: slower, but better narrative flow and continuity

### Selective Mode
- Write specific chapters by number
- Useful for: rewriting chapters after editorial feedback, filling gaps

## Quality Checklist Per Chapter

Before a chapter is considered complete:
- [ ] All key beats from the outline are covered
- [ ] Word count is within ±10% of target
- [ ] Opening paragraph hooks the reader
- [ ] Ending creates momentum to the next chapter
- [ ] Voice matches the brief (vocabulary, tone, formality)
- [ ] No meta-commentary or notes in the file (pure prose only)
- [ ] File follows manuscript-format conventions (H1 title, scene breaks with ---)

## Word Count Targets

Run after each chapter: `python3 tools/word_count.py`

General ranges from the manuscript-format skill:
| Genre | Per Chapter | Total |
|-------|------------|-------|
| Commercial fiction | 2,000-4,000 | 60,000-90,000 |
| Literary fiction | 3,000-5,000 | 70,000-100,000 |
| Self-help/Business | 3,000-5,000 | 40,000-60,000 |
| Memoir | 3,000-5,000 | 60,000-80,000 |

## Handling Writer's Block

If a chapter-writer agent produces weak output:
1. Re-run with more specific direction: "Focus on [specific aspect] for this chapter"
2. Try a different angle: "Start this chapter with [a story / a surprising fact / dialogue]"
3. Break it down: write section by section instead of the full chapter at once

## Post-Writing Validation
```bash
python3 tools/word_count.py              # Check all word counts
python3 tools/validate_outline.py        # Verify all chapters written
python3 tools/progress_tracker.py        # Full status dashboard
```
