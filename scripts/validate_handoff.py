#!/usr/bin/env python3
"""
Validate AGENT_CONTEXT_HANDOFF.md structure and format.

Usage:
    python scripts/validate_handoff.py

Exit codes:
    0 - All checks passed
    1 - Validation failed
"""

import re
import sys
from datetime import datetime
from pathlib import Path


def validate_handoff_document():
    """Validate the handoff document structure."""
    
    handoff_path = Path("AGENT_CONTEXT_HANDOFF.md")
    
    if not handoff_path.exists():
        print(f"❌ ERROR: {handoff_path} not found")
        print(f"\nExpected location: {handoff_path.absolute()}")
        print(f"\nMake sure you're running this from your project root directory.")
        return False
    
    content = handoff_path.read_text(encoding="utf-8")
    lines = content.split("\n")
    
    errors = []
    warnings = []
    
    # Check 1: Required sections exist
    required_sections = [
        "## 📋 CURRENT CONTEXT",
        "## 🤝 AGENT HANDOFFS",
        "## 📝 HANDOFF LOG",
        "## 🧠 KNOWLEDGE SHARED",
        "## 🎯 PENDING HANDOFFS",
        "## ⚠️ CRITICAL RULES FOR AGENTS",
        "## 📖 HOW TO USE THIS DOCUMENT",
    ]
    
    for section in required_sections:
        if section not in content:
            errors.append(f"Missing required section: {section}")
    
    # Check 2: Handoff entries are properly formatted
    handoff_pattern = re.compile(r"^### \[(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2})\] (.+) → (.+)")
    handoff_entries = []
    
    for i, line in enumerate(lines):
        if line.startswith("### [20"):  # Handoff entry
            match = handoff_pattern.match(line)
            if not match:
                errors.append(f"Line {i+1}: Invalid handoff format: {line[:50]}...")
            else:
                date_str, time_str, from_agent, to_agent = match.groups()
                try:
                    entry_date = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
                    handoff_entries.append((i+1, entry_date, line))
                except ValueError:
                    errors.append(f"Line {i+1}: Invalid date/time format: {date_str} {time_str}")
    
    # Check 3: Handoffs are in reverse chronological order (newest first)
    if len(handoff_entries) > 1:
        # Find where "ARCHIVED HANDOFFS" section starts
        archived_line = None
        for i, line in enumerate(lines):
            if "## 📦 ARCHIVED HANDOFFS" in line:
                archived_line = i
                break
        
        # Only check active handoffs (before archive section)
        active_handoffs = [h for h in handoff_entries if archived_line is None or h[0] < archived_line]
        
        for i in range(len(active_handoffs) - 1):
            current_date = active_handoffs[i][1]
            next_date = active_handoffs[i+1][1]
            if current_date < next_date:
                warnings.append(
                    f"Handoffs may be out of order:\n"
                    f"  Line {active_handoffs[i][0]}: {current_date}\n"
                    f"  Line {active_handoffs[i+1][0]}: {next_date}"
                )
    
    # Check 4: Recent Decisions has max 4 entries
    decisions_section = re.search(r"### Recent Decisions \(Last 4\)(.*?)###", content, re.DOTALL)
    if decisions_section:
        decision_count = len(re.findall(r"^\d+\.", decisions_section.group(1), re.MULTILINE))
        if decision_count > 4:
            warnings.append(f"Recent Decisions has {decision_count} entries (should be max 4)")
    
    # Check 5: Last Updated date is recent (within 7 days)
    last_updated_match = re.search(r"\*\*Last Updated:\*\* (\d{4}-\d{2}-\d{2})", content)
    if last_updated_match:
        last_updated_str = last_updated_match.group(1)
        try:
            last_updated = datetime.strptime(last_updated_str, "%Y-%m-%d")
            days_old = (datetime.now() - last_updated).days
            if days_old > 7:
                warnings.append(f"Last Updated is {days_old} days old (should update weekly)")
        except ValueError:
            errors.append(f"Invalid Last Updated date format: {last_updated_str}")
    else:
        warnings.append("Missing 'Last Updated' in header (recommended to track freshness)")
    
    # Check 6: Status indicators are used correctly
    valid_indicators = ["🚨 URGENT", "🚧 IN PROGRESS", "✅ COMPLETED", "📦 ARCHIVED", "✅ SUPERSEDED"]
    
    for i, line in enumerate(lines):
        if line.startswith("### [20") and not any(indicator in line for indicator in valid_indicators):
            # Check if status is in next few lines
            next_lines = lines[i:min(i+5, len(lines))]
            has_status = any(any(indicator in l for indicator in valid_indicators) for l in next_lines)
            if not has_status:
                warnings.append(f"Handoff entry may be missing status indicator: {line[:60]}...")
    
    # Print results
    print("=" * 60)
    print("HANDOFF DOCUMENT VALIDATION")
    print("=" * 60)
    
    if not errors and not warnings:
        print("✅ All checks passed! Document is well-formatted.")
        return True
    
    if errors:
        print(f"\n❌ ERRORS ({len(errors)}):")
        for error in errors:
            print(f"  • {error}")
    
    if warnings:
        print(f"\n⚠️  WARNINGS ({len(warnings)}):")
        for warning in warnings:
            print(f"  • {warning}")
    
    print("\n" + "=" * 60)
    
    if errors:
        print("❌ Validation FAILED - please fix errors above")
        return False
    else:
        print("⚠️  Validation PASSED with warnings - consider addressing them")
        return True


if __name__ == "__main__":
    success = validate_handoff_document()
    sys.exit(0 if success else 1)
