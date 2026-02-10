#!/bin/bash
# Pre-chapter validation hook (PreToolUse: Write)
# Blocks chapter writes if no book outline exists.
# Only applies to files in manuscript/chapters/ - passes through everything else.

# Check if this write targets a chapter file
if echo "$CLAUDE_TOOL_INPUT" | grep -q "manuscript/chapters/"; then
    if [ ! -f "manuscript/book-outline.md" ]; then
        echo "BLOCKED: Cannot write chapters without an approved outline." >&2
        echo "Run /start-book first to create the book brief and outline." >&2
        exit 1
    fi
fi

exit 0
