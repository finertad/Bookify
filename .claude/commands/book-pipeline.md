---
description: Run the complete book creation pipeline from interview through compilation with human approval gates between each phase
argument-hint: "[optional: book idea to start with]"
---

# Full Book Pipeline

You are orchestrating the complete book creation pipeline. Execute all 7 phases in order with approval gates between each. This is the master workflow.

## Overview
```
Phase 1: Interview → Phase 2: Research → Phase 3: Outline → [APPROVAL]
Phase 4: Writing → Phase 5: Editing → Phase 6: Fact-Check → Phase 7: Compile
```

Create a todo list with all 7 phases to track progress.

---

## Phase 1: Discovery (Interview)

Create the manuscript directory structure: `manuscript/`, `manuscript/chapters/`, `manuscript/front-matter/`, `manuscript/back-matter/`, `manuscript/output/`

Launch the book-interviewer agent:
- Task: "Interview the author about their book project. Context: $ARGUMENTS. Ask progressive questions and create manuscript/book-brief.md."

**Gate**: After completion, verify `manuscript/book-brief.md` exists. Ask:
- "Brief complete. Review it and let me know: proceed to research, revise the brief, or stop here?"

---

## Phase 2: Research

Launch the book-researcher agent:
- Task: "Research the market, competition, and content for the book in manuscript/book-brief.md. Use firecrawl for web research. Save to manuscript/research-notes.md."

**Gate**: After completion, summarize key findings. Ask:
- "Research complete. Proceed to outline creation, or want me to research something specific?"

---

## Phase 3: Architecture (Outline)

Launch the book-architect agent:
- Task: "Read manuscript/book-brief.md and manuscript/research-notes.md. Create a detailed chapter-by-chapter outline. Save to manuscript/book-outline.md."

**CRITICAL GATE**: Present the outline summary to the user. This is the most important approval point.
- "Here's the proposed structure: [chapter count] chapters, [total word count] target. Review the outline at manuscript/book-outline.md."
- Options: "Approved - start writing", "Needs changes" (discuss and regenerate), "Stop here"

Do NOT proceed to writing without explicit approval.

---

## Phase 4: Writing (Chapters)

Determine writing mode from the brief:
- Non-fiction → parallel (all chapters at once via background tasks)
- Fiction → sequential (one at a time for continuity)

Launch chapter-writer agents for each chapter. Track progress with the todo list.

**Gate**: After every 3 chapters complete (or all chapters for short books):
- Run `python3 tools/word_count.py` and report progress
- Ask: "Continue writing remaining chapters?"

After all chapters complete:
- Run `python3 tools/validate_outline.py`
- Report statistics
- Ask: "All chapters written. Proceed to editing?"

---

## Phase 5: Editing

Launch the book-editor agent:
- Task: "Read all chapters in manuscript/chapters/ along with manuscript/book-brief.md. Perform continuity, voice, structure, and line editing. Create manuscript/editorial-notes.md and make surgical edits to chapters."

**Gate**: After completion, summarize the editorial findings.
- "Editing complete. [N] edits made, [N] issues flagged for your review. Check manuscript/editorial-notes.md."
- Ask: "Proceed to fact-checking (non-fiction) or skip to compilation?"

---

## Phase 6: Fact-Checking (Non-Fiction Only)

Check the genre from `manuscript/book-brief.md`. If fiction, skip to Phase 7.

Launch the fact-checker agent:
- Task: "Read all chapters in manuscript/chapters/. Verify factual claims using firecrawl. Save report to manuscript/fact-check-report.md."

**Gate**: After completion, summarize findings.
- "Fact-check complete. [N] claims verified, [N] issues found. Review manuscript/fact-check-report.md."
- If corrections needed: "Should I apply the corrections to the chapters?"
- Ask: "Proceed to compilation?"

---

## Phase 7: Compilation

Launch the book-compiler agent:
- Task: "Compile the final manuscript. Verify all chapters exist, create front/back matter if needed, run tools/compile_manuscript.py and tools/word_count.py. Output to manuscript/output/."

After completion, present the final report:

```
Your manuscript is ready!

  File: manuscript/output/manuscript-full.md
  Chapters: [N]
  Total words: [N]

  Pipeline completed: Interview → Research → Outline → Writing → Editing → [Fact-Check] → Compilation
```

Run the progress tracker for a final summary:
```bash
python3 tools/progress_tracker.py
```

---

## Error Recovery

If any phase fails:
- Report the error clearly
- Suggest: "Would you like to retry this phase, skip it, or stop the pipeline?"
- The pipeline can be resumed from any phase since each saves its output to files

## Important Rules
- NEVER skip approval gates (especially Phase 3: outline approval)
- Each phase must complete before the next begins
- Track progress with the todo list throughout
- If the user wants to stop, report what's been completed and how to resume
