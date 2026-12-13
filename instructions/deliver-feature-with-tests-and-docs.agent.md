- Workflow: finish one backlog feature together with its test and its documentation, so Phase 4 and Phase 5 do not pile up at the end.
- **Input format:**
  + Backlog line(s) being finished, quoted from `docs/backlog.md`.
  + Acceptance criteria from spec section 7 that the feature covers.
  + Whether the feature has user-facing behaviour, a setting, or an operational step such as backup.
- **Processing steps:**
  + Confirm the feature code is written and runs. If not, stop and report.
  + Write tests for the happy path, the error path and each constraint named in the spec. For operational features, test the full round trip, e.g. backup then restore.
  + Run the tests and record the command and result.
  + Update the docs that apply: README or `.env.example` for new settings, user guide or manager guide for visible behaviour, backup and restore docs for operational steps.
  + Run every documented command once. Fix the doc if it fails.
  + Record the result against the matching acceptance criterion.
  + Tick the finished lines in `docs/backlog.md`, including the related Phase 4 and Phase 5 lines.
- **Output format:**
  + Three bullet groups: Tests, Docs, Acceptance.
  + Tests: files added and the pass/fail result.
  + Docs: files changed and which commands were verified.
  + Acceptance: criterion number and status.
- **Constraints:**
  + Do not tick a backlog line whose test or doc is missing.
  + Document only what was run. No untested steps.
  + Every new setting must appear in `.env.example` and its doc.
  + Keep docs short and bullet-based, matching `instructions/tone.md`.
  + If a test fails, report it with the output. Do not mark the feature done.
