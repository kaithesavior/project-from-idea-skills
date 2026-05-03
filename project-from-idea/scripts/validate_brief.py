#!/usr/bin/env python3
"""Validate a Project From Idea markdown brief for required structure."""

from __future__ import annotations

import re
import sys
from pathlib import Path


REQUIRED_HEADINGS = [
    "# Master Development Brief",
    "## 1. Idea Snapshot",
    "## 2. Assumptions and Open Questions",
    "## 3. Product Definition",
    "## 4. User Experience and Screens",
    "## 5. Functional Requirements",
    "## 6. Non-Functional Requirements",
    "## 7. Technical Architecture",
    "## 8. Data Model",
    "## 9. API and Integration Contracts",
    "## 10. AI Behavior Specification",
    "## 11. Implementation Plan",
    "## 12. Test and QA Plan",
    "## 13. Acceptance Criteria",
    "## 14. Deployment and Operations",
    "## 15. Agent Handoff Prompts",
]


def normalize_heading(line: str) -> str:
    return re.sub(r"\s+", " ", line.strip())


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python validate_brief.py <brief.md>")
        return 2

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"Brief not found: {path}")
        return 2

    text = path.read_text(encoding="utf-8")
    headings = {normalize_heading(line) for line in text.splitlines() if line.lstrip().startswith("#")}
    missing = [heading for heading in REQUIRED_HEADINGS if heading not in headings]

    if missing:
        print("Brief is missing required headings:")
        for heading in missing:
            print(f"- {heading}")
        return 1

    weak_signals = []
    checks = {
        "assumption table": r"\|\s*Assumption\s*\|\s*Confidence\s*\|\s*Impact if wrong\s*\|",
        "requirements table": r"\|\s*ID\s*\|\s*Requirement\s*\|\s*Priority\s*\|",
        "acceptance table": r"\|\s*ID\s*\|\s*Criteria\s*\|\s*Maps to requirement\s*\|",
        "task cards": r"###\s+Task\s+\d+",
        "verification": r"Verification command|Verification|manual smoke|smoke test",
    }

    for name, pattern in checks.items():
        if not re.search(pattern, text, flags=re.IGNORECASE):
            weak_signals.append(name)

    if weak_signals:
        print("Brief has the required headings but may be weak in:")
        for signal in weak_signals:
            print(f"- {signal}")
        return 1

    print("Brief structure looks complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
