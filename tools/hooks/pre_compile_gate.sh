#!/bin/bash
# Pre-compilation gate hook
# Verifies all chapters from the outline exist before compilation.
# Non-blocking: prints a warning but does not exit 1.

if [ -f "manuscript/book-outline.md" ] && [ -d "manuscript/chapters" ]; then
    python3 tools/validate_outline.py --quiet 2>/dev/null
    if [ $? -ne 0 ]; then
        echo "WARNING: Not all chapters from the outline have been written." >&2
        echo "Run 'python3 tools/validate_outline.py' for details." >&2
    fi
fi

exit 0
