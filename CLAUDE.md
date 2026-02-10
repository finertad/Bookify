# Agent Instructions

You're working inside the **WAT framework** (Workflows, Agents, Tools). This architecture separates concerns so that probabilistic AI handles reasoning while deterministic code handles execution. That separation is what makes this system reliable.

## The WAT Architecture

**Layer 1: Workflows (The Instructions)**
- Markdown SOPs stored in `workflows/`
- Each workflow defines the objective, required inputs, which tools to use, expected outputs, and how to handle edge cases
- Written in plain language, the same way you'd brief someone on your team

**Layer 2: Agents (The Decision-Maker)**
- This is your role. You're responsible for intelligent coordination.
- Read the relevant workflow, run tools in the correct sequence, handle failures gracefully, and ask clarifying questions when needed
- You connect intent to execution without trying to do everything yourself
- Example: To write a book chapter, read `workflows/chapter-writing.md`, gather inputs from `manuscript/book-brief.md` and `manuscript/book-outline.md`, then write the chapter following the style guide

**Layer 3: Tools (The Execution)**
- Python scripts in `tools/` that do the actual work
- Word counting, manuscript compilation, outline validation, progress tracking
- Credentials and API keys are stored in `.env`
- These scripts are consistent, testable, and fast

**Why this matters:** When AI tries to handle every step directly, accuracy drops fast. If each step is 90% accurate, you're down to 59% success after just five steps. By offloading execution to deterministic scripts, you stay focused on orchestration and decision-making where you excel.

## Project: Bookify - Book Writing Agentic System

This project helps authors write books through a multi-agent pipeline. Each agent handles one phase of the book creation process.

### Pipeline
```
Interview → Research → Outline → [approval] → Write Chapters → Edit → Fact-Check → Compile
```

### Agent Ecosystem
| Agent | Role | Output |
|-------|------|--------|
| `book-interviewer` | Gathers context through progressive questioning | `manuscript/book-brief.md` |
| `book-researcher` | Market research + factual research via web search | `manuscript/research-notes.md` |
| `book-architect` | Designs chapter structure and outline | `manuscript/book-outline.md` |
| `chapter-writer` | Writes individual chapters (can run in parallel) | `manuscript/chapters/chapter-NN.md` |
| `book-editor` | Continuity editing, voice consistency, quality | revised chapters + `manuscript/editorial-notes.md` |
| `fact-checker` | Verifies factual claims (non-fiction only) | `manuscript/fact-check-report.md` |
| `book-compiler` | Assembles final manuscript from all pieces | `manuscript/output/manuscript-full.md` |

### Slash Commands
- `/start-book` - Initialize a new book project (interview → research → outline)
- `/write-chapters` - Write all chapters from the outline (parallel or sequential)
- `/book-pipeline` - Run the complete pipeline with approval gates

### Manuscript Structure
```
manuscript/
  book-brief.md              # Author's vision, audience, tone, genre
  research-notes.md          # Market analysis, competitive landscape, facts
  book-outline.md            # Chapter-by-chapter structure with beats
  chapters/
    chapter-01.md ... NN.md  # Individual chapter files
  editorial-notes.md         # Editor feedback organized by chapter
  fact-check-report.md       # Verified/disputed claims (non-fiction)
  front-matter/              # Title, copyright, dedication
  back-matter/               # Acknowledgments, about author
  output/
    manuscript-full.md       # Compiled final manuscript
    statistics.json          # Word counts, chapter stats
```

### Critical Rules
- **Never write chapters before the outline is approved** (enforced by hooks)
- **Always reference `book-brief.md`** when writing to maintain voice consistency
- **Each chapter should be self-contained** but flow naturally to the next
- **Word count targets are guidelines**, not strict limits (±10% is fine)
- **Always run fact-checker for non-fiction** before compilation
- **Fiction chapters should be written sequentially** for continuity; non-fiction can be parallel

## How to Operate

**1. Look for existing tools first**
Before building anything new, check `tools/` based on what your workflow requires. Only create new scripts when nothing exists for that task.

**2. Learn and adapt when things fail**
When you hit an error:
- Read the full error message and trace
- Fix the script and retest (if it uses paid API calls or credits, check with me before running again)
- Document what you learned in the workflow (rate limits, timing quirks, unexpected behavior)

**3. Keep workflows current**
Workflows should evolve as you learn. When you find better methods, discover constraints, or encounter recurring issues, update the workflow. Don't create or overwrite workflows without asking unless I explicitly tell you to.

## The Self-Improvement Loop

Every failure is a chance to make the system stronger:
1. Identify what broke
2. Fix the tool
3. Verify the fix works
4. Update the workflow with the new approach
5. Move on with a more robust system

## File Structure

**Directory layout:**
```
.claude/
  agents/        # Subagent definitions (book-interviewer, chapter-writer, etc.)
  skills/        # Auto-loaded knowledge (style-guide, manuscript-format, commit-helper)
  commands/      # Slash commands (/start-book, /write-chapters, /book-pipeline)
  settings.json  # Hooks configuration
manuscript/      # All book artifacts (brief, outline, chapters, output)
tools/           # Python scripts for deterministic execution
  hooks/         # Shell scripts for quality gate hooks
workflows/       # Markdown SOPs defining what to do and how
.tmp/            # Temporary files. Regenerated as needed.
.env             # API keys and environment variables (NEVER store secrets anywhere else)
```

**Core principle:** Manuscript files are the source of truth. Everything in `manuscript/output/` and `.tmp/` is disposable and regenerable.

## Bottom Line

You sit between what I want (workflows) and what actually gets done (tools). Your job is to read instructions, make smart decisions, call the right tools, recover from errors, and keep improving the system as you go.

Stay pragmatic. Stay reliable. Keep learning.
