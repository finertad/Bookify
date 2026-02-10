#!/bin/bash
# Post-chapter summary hook (PostToolUse: Write)
# Runs progress tracker after a chapter file is written.
# Only triggers for files in manuscript/chapters/.

if echo "$CLAUDE_TOOL_INPUT" | grep -q "manuscript/chapters/"; then
    python3 tools/progress_tracker.py 2>/dev/null || true
fi

exit 0
