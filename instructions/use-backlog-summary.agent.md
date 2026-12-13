- Workflow: count backlog tasks and estimate effort with `tools/backlog_summary.py` instead of counting by hand.
- **When to use:**
  + The user asks how many tasks, how much effort or how many days remain, in total or by phase, priority or size.
  + The user asks for a plan with a team size, such as "how long with 2 people".
  + Do not use it for the weekly status report. Follow the weekly report instructions instead.
  + Do not use it for tasks outside `docs/backlog.md`.
- **Input format:**
  + Group by: `phase` (default), `priority` or `size`.
  + Filters, all optional: priority P0, P1 or P2; phase name text; open tasks only.
  + People working in parallel: number greater than 0. Default 1.
  + If a value is unclear, use the default and say so.
- **Processing steps:**
  + Run `python3 tools/backlog_summary.py [--group-by G] [--priority P] [--phase TEXT] [--open-only] [--people N]`.
  + Example: `python3 tools/backlog_summary.py --group-by priority --open-only --people 2`.
  + If the tool exits with "No tasks matched", report that and ask for different filters.
- **Output format:**
  + The table from the tool: one row per group with Tasks and Days, then the Total row.
  + One bullet with the working-days figure for the team size used.
  + Copy the figures from the tool output. Do not recalculate them.
- **Constraints:**
  + Days use the upper bounds of the size key (S = 0.5, M = 1, L = 2). Say that it is an upper-bound estimate.
  + Dividing by people assumes tasks can run in parallel. Say so when `--people` is above 1.
  + Do not edit the backlog while reading it.
