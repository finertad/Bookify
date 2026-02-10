# Book Pipeline Workflow

## Objective
Guide a book from initial concept through completed manuscript using the 7-agent pipeline with quality gates between each phase.

## Required Inputs
- Author's idea or concept (even a rough one)

## Pipeline Phases

### Phase 1: Interview → `manuscript/book-brief.md`
**Agent**: book-interviewer
**Duration**: ~10-15 minutes of interactive Q&A
**Process**: Progressive questioning across 4 rounds (big picture → genre/structure → voice/tone → confirmation)
**Gate**: User reviews and approves the brief

### Phase 2: Research → `manuscript/research-notes.md`
**Agent**: book-researcher
**Duration**: ~5-10 minutes
**Process**: Market research, competitive analysis, content research via firecrawl
**Gate**: User reviews research findings
**Skip condition**: User can skip if they have deep domain knowledge already

### Phase 3: Outline → `manuscript/book-outline.md`
**Agent**: book-architect
**Duration**: ~5-10 minutes
**Process**: Designs chapter structure, narrative arc, key beats per chapter
**CRITICAL GATE**: User MUST approve the outline before writing begins. This is the most important checkpoint - the outline is the blueprint for everything that follows.

### Phase 4: Writing → `manuscript/chapters/chapter-NN.md`
**Agent**: chapter-writer (multiple instances)
**Duration**: ~5-15 minutes per chapter depending on length
**Process**:
- Non-fiction: all chapters in parallel (faster, chapters are independent)
- Fiction: sequential writing (slower, but maintains continuity)
**Gate**: User reviews sample chapters after first 3 complete

### Phase 5: Editing → revised chapters + `manuscript/editorial-notes.md`
**Agent**: book-editor
**Duration**: ~10-20 minutes for full manuscript
**Process**: Four passes - continuity, voice, structure, line editing
**Gate**: User reviews editorial notes and flagged issues

### Phase 6: Fact-Checking → `manuscript/fact-check-report.md`
**Agent**: fact-checker
**Duration**: ~10-15 minutes
**Process**: Verify all factual claims via firecrawl
**Skip condition**: Fiction-only projects (unless historically grounded)
**Gate**: User reviews incorrect/disputed claims

### Phase 7: Compilation → `manuscript/output/manuscript-full.md`
**Agent**: book-compiler
**Duration**: ~2-5 minutes
**Process**: Assemble front matter + chapters + back matter, generate statistics
**Output**: Complete manuscript ready to read

## Tools Used
| Tool | Phase | Purpose |
|------|-------|---------|
| `tools/word_count.py` | 4, 5, 7 | Track word counts |
| `tools/validate_outline.py` | 4, 7 | Verify all chapters written |
| `tools/progress_tracker.py` | All | Dashboard of completion status |
| `tools/compile_manuscript.py` | 7 | Assemble final manuscript |

## Edge Cases

### Author changes mind mid-pipeline
- Any phase can be re-run. Files are overwritten with new versions.
- If the outline changes after chapters are written, affected chapters need rewriting.

### Chapter writer goes off-outline
- The book-editor catches this in Pass 3 (Structure & Pacing)
- Flagged for human review with specific notes

### Firecrawl unavailable
- Research and fact-checking phases note what couldn't be verified
- Pipeline can continue without these phases

### Pipeline interrupted
- All progress is saved in files. Resume from any phase.
- Run `python3 tools/progress_tracker.py` to see current state.

## Slash Commands
- `/start-book` - Runs Phases 1-3
- `/write-chapters` - Runs Phase 4
- `/book-pipeline` - Runs all 7 phases end-to-end
