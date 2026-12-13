#!/usr/bin/env python3
"""Summarise docs/backlog.md: task counts and estimated days by phase, priority or size."""
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

TASK = re.compile(r"^- \[( |x)\] \*\*(P[0-2]) · ([SML])\*\*")
PHASE = re.compile(r"^## (Phase \d+: .+)")
# Upper bounds from the backlog key: S < 0.5 day, M up to 1 day, L 1-2 days.
DAYS = {"S": 0.5, "M": 1.0, "L": 2.0}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--file", default="docs/backlog.md", help="backlog file (default: docs/backlog.md)")
    p.add_argument("--group-by", choices=["phase", "priority", "size"], default="phase")
    p.add_argument("--priority", choices=["P0", "P1", "P2"], help="only count this priority")
    p.add_argument("--phase", help="only count phases whose name contains this text")
    p.add_argument("--open-only", action="store_true", help="skip tasks already ticked")
    p.add_argument("--people", type=float, default=1, help="people working in parallel (default: 1)")
    a = p.parse_args()
    if a.people <= 0:
        sys.exit("Error: --people must be greater than 0")

    path = Path(a.file)
    if not path.is_file():
        sys.exit(f"Error: file not found: {path}")

    groups = defaultdict(lambda: [0, 0.0])
    phase = None
    for line in path.read_text().splitlines():
        if m := PHASE.match(line):
            phase = m.group(1)
            continue
        m = TASK.match(line)
        if not m or phase is None:
            continue
        done, prio, size = m.groups()
        if a.open_only and done == "x":
            continue
        if a.priority and prio != a.priority:
            continue
        if a.phase and a.phase.lower() not in phase.lower():
            continue
        key = {"phase": phase, "priority": prio, "size": size}[a.group_by]
        groups[key][0] += 1
        groups[key][1] += DAYS[size]

    if not groups:
        sys.exit("No tasks matched.")

    print(f"{a.group_by.capitalize():<40}{'Tasks':>7}{'Days':>8}")
    for k in sorted(groups):
        n, d = groups[k]
        print(f"{k:<40}{n:>7}{d:>8.1f}")
    tn = sum(g[0] for g in groups.values())
    td = sum(g[1] for g in groups.values())
    print(f"{'Total':<40}{tn:>7}{td:>8.1f}")
    print(f"\nEstimate uses upper bounds (S=0.5, M=1, L=2 days). "
          f"With {a.people:g} person(s): about {td / a.people:.1f} working days.")


if __name__ == "__main__":
    main()
