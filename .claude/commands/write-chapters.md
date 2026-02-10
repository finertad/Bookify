---
description: Write all chapters from the approved outline. Spawns chapter-writer agents in parallel (non-fiction) or sequentially (fiction). Specify chapter numbers to write specific ones.
argument-hint: "[optional: chapter numbers like '1 3 5', a range like '1-5', or 'all']"
---

# Write Chapters

You are orchestrating the chapter writing phase. This command reads the outline and spawns chapter-writer agents.

## Step 1: Validate Prerequisites

Check that `manuscript/book-outline.md` exists. If not:
- Print: "No outline found. Run `/start-book` first to create the book brief and outline."
- Stop.

Also read `manuscript/book-brief.md` to determine the genre (fiction vs non-fiction).

## Step 2: Parse the Outline

Read `manuscript/book-outline.md` and extract:
- Total chapter count
- Chapter numbers and titles
- Target word counts per chapter

## Step 3: Determine Which Chapters to Write

Check `$ARGUMENTS`:
- If empty or "all": write all chapters from the outline
- If specific numbers (e.g., "1 3 5"): write only those chapters
- If a range (e.g., "1-5"): write chapters 1 through 5
- Skip chapters that already exist in `manuscript/chapters/` (unless the user explicitly asks to rewrite)

Report which chapters will be written and which already exist.

## Step 4: Choose Writing Mode

Detect from `manuscript/book-brief.md`:

**Non-fiction** → Default to parallel mode:
- Launch all chapter-writer agents simultaneously using Task tool with `run_in_background: true`
- Each agent writes independently (non-fiction chapters are largely self-contained)

**Fiction** → Default to sequential mode:
- Write chapters one at a time in order
- Each chapter-writer reads the previous chapter for continuity
- Slower but produces better narrative flow

Ask the user to confirm the mode:
- "This is [fiction/non-fiction]. I recommend [parallel/sequential] writing. Proceed?"
- Options: "Yes, [recommended mode]", "[Alternative mode]", "Cancel"

## Step 5: Launch Writers

Create a todo list tracking each chapter.

**Parallel mode:**
For each chapter to write, launch a Task with `run_in_background: true`:
- Task prompt: "You are the chapter-writer agent. Write chapter [N]: '[Title]' for the book. Read manuscript/book-brief.md for voice/tone and manuscript/book-outline.md for this chapter's beats and structure. Target word count: [N] words. Save to manuscript/chapters/chapter-[NN].md."
- Use `subagent_type: "general-purpose"`

**Sequential mode:**
For each chapter in order, launch a Task (wait for each to complete before starting the next):
- Same prompt as above, plus: "Read the previous chapter at manuscript/chapters/chapter-[NN-1].md for continuity before writing."

## Step 6: Monitor Progress

As each chapter completes:
- Mark it done in the todo list
- Run: `python3 tools/word_count.py` to show updated statistics

## Step 7: Completion Report

After all chapters are written:
- Run: `python3 tools/word_count.py` for final statistics
- Run: `python3 tools/validate_outline.py` to verify coverage
- Report: total chapters, total words, any chapters that came in under/over target

Suggest next step: "All chapters written. Run the book-editor agent for editorial review, or run `/book-pipeline` to continue through editing and compilation."
