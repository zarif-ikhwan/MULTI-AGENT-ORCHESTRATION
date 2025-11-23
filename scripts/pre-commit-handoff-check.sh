#!/bin/bash
#
# Git pre-commit hook to remind about handoff document validation
# 
# Installation:
#   cp scripts/pre-commit-handoff-check.sh .git/hooks/pre-commit
#   chmod +x .git/hooks/pre-commit
#

# Check if handoff document was modified
if git diff --cached --name-only | grep -q "AGENT_CONTEXT_HANDOFF.md"; then
    echo ""
    echo "⚠️  AGENT_CONTEXT_HANDOFF.md was modified"
    echo ""
    echo "Running validation..."
    echo ""
    
    # Run validator
    if python3 scripts/validate_handoff.py; then
        echo ""
        echo "✅ Validation passed! Ready to commit."
        echo ""
    else
        echo ""
        echo "❌ Validation failed! Please fix errors before committing."
        echo ""
        echo "To skip this check (not recommended):"
        echo "  git commit --no-verify"
        echo ""
        exit 1
    fi
fi

# Allow commit to proceed
exit 0
