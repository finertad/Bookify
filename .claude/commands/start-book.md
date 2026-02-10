---
description: Initialize a new book project by running the interviewer, researcher, and architect agents with approval gates between each phase
argument-hint: "[optional: book idea or genre, e.g. 'a thriller about AI consciousness']"
---

# Start a New Book Project

You are orchestrating the discovery phase of a new book project. Execute these steps in order with user approval between each.

## Step 1: Setup
Create the manuscript directory structure:
- `manuscript/`
- `manuscript/chapters/`
- `manuscript/front-matter/`
- `manuscript/back-matter/`
- `manuscript/output/`

## Step 2: Interview (book-interviewer agent)
Launch the book-interviewer agent via the Task tool.

If the user provided an argument (accessible as `$ARGUMENTS`), include it in the task prompt:
- Task prompt: "Interview the author about their book project. Initial context from the author: [argument]. Ask progressive questions to fill in the gaps and create manuscript/book-brief.md."
- If no argument: "Interview the author about their new book project. Ask progressive questions and create manuscript/book-brief.md."

Use `subagent_type: "general-purpose"` and reference the book-interviewer agent instructions.

Wait for the interviewer to complete and verify `manuscript/book-brief.md` exists.

## Step 3: Research Gate
Ask the user: "Book brief is complete. Would you like to proceed with market and content research?"

Options:
- "Yes, research the market" → proceed to Step 4
- "Skip research, go to outline" → skip to Step 5
- "Stop here for now" → end

## Step 4: Research (book-researcher agent)
Launch the book-researcher agent via the Task tool:
- Task prompt: "Research the market, competition, and content for the book described in manuscript/book-brief.md. Use firecrawl for web research. Save findings to manuscript/research-notes.md."

Wait for completion and verify `manuscript/research-notes.md` exists.

## Step 5: Outline Gate
Ask the user: "Research is complete. Ready to create the book outline?"

Options:
- "Yes, create the outline" → proceed to Step 6
- "Stop here for now" → end

## Step 6: Architecture (book-architect agent)
Launch the book-architect agent via the Task tool:
- Task prompt: "Read manuscript/book-brief.md and manuscript/research-notes.md (if it exists). Create a detailed chapter-by-chapter outline and save it to manuscript/book-outline.md."

Wait for completion and verify `manuscript/book-outline.md` exists.

## Step 7: Final Report
Present to the user:
- Summary of what was created
- Key decisions from the outline (chapter count, structure approach)
- Next step: "Run `/write-chapters` when you're ready to start writing, or review the outline first."

Run the progress tracker to show current status:
```bash
python3 tools/progress_tracker.py
```
