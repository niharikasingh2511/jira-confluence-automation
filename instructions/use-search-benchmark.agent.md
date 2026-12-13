- Workflow: check search speed against generated notes with `tools/search_benchmark.py` instead of timing queries by hand.
- **When to use:**
  + The user asks whether search is fast enough, or to run the "10,000 generated notes, under 500 ms" check from `docs/backlog.md`.
  + Do not use it to test search ranking, snippets or permission filtering. It measures raw FTS5 speed on random text only.
  + Do not use it to test the real app schema or API. Say that this needs a separate test.
- **Input format:**
  + Notes count: whole number greater than 0. Default 10000.
  + Queries: one or more FTS5 queries. Default is four built-in ones.
  + Target in ms: default 500.
  + If the user gives none of these, use the defaults. Do not ask.
- **Processing steps:**
  + Run `python3 tools/search_benchmark.py [--notes N] [--queries Q ...] [--runs N] [--target-ms MS]`.
  + Example: `python3 tools/search_benchmark.py --notes 10000 --target-ms 500`.
  + Add `--seed` only when the user wants a repeatable run, and `--db FILE` only when they want to keep the database.
  + Exit code 0 means PASS and 1 means FAIL. Any other error: report the message and ask for corrected input.
- **Output format:**
  + Bullets: Result (PASS or FAIL), Slowest run in ms, Target in ms, Notes count.
  + Then one bullet per query with hits, median ms and max ms.
  + Copy the figures from the tool output. Do not recalculate them.
- **Constraints:**
  + Timings depend on the machine. Say so when reporting.
  + State that permission filtering is not included in these timings.
  + Do not tick the backlog line unless the real-schema check is also done.
