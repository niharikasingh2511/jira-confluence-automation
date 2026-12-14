#!/usr/bin/env python3
"""Validate checklist structure in one or more Markdown backlog files."""
import argparse
import json
import re
import sys
from pathlib import Path

CHECKLIST = re.compile(r"^\s*-\s+\[")
TASK = re.compile(r"^- \[(?P<checked> |x|X)\] \*\*(?P<priority>P[0-2]) · (?P<size>[SML])\*\* (?P<title>\S.*)$")
APPROACH = re.compile(r"\bApproach\s+(\d+)\b")


def validate_file(name):
    path = Path(name)
    result = {"path": name, "status": "PASS", "checklist_items": 0, "errors": []}

    if not path.is_file():
        result["errors"].append({"line": None, "message": "File not found or not a regular file."})
    else:
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeError) as error:
            result["errors"].append({"line": None, "message": f"Unable to read file: {error}"})
        else:
            for line_number, line in enumerate(lines, start=1):
                if not CHECKLIST.match(line):
                    continue
                result["checklist_items"] += 1
                match = TASK.fullmatch(line)
                if not match:
                    result["errors"].append({
                        "line": line_number,
                        "message": "Checklist item must match '- [ ] **P0 · S** Description' with valid priority, size, and a non-empty description.",
                    })
                    continue
                for approach in APPROACH.findall(match.group("title")):
                    if approach not in {"2", "3"}:
                        result["errors"].append({
                            "line": line_number,
                            "message": f"Unsupported approach {approach}; expected 2 or 3.",
                        })

    if result["errors"]:
        result["status"] = "FAIL"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", help="Markdown backlog files to validate independently")
    args = parser.parse_args()

    files = [validate_file(name) for name in args.files]
    report = {
        "status": "PASS" if all(item["status"] == "PASS" for item in files) else "FAIL",
        "files": files,
    }
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
