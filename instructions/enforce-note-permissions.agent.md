- Workflow: make any endpoint that returns note data (list, read, search, export, versions) respect the permission rules, and prove it with the shared test matrix.
- **Input format:**
  + Endpoint path and HTTP method, e.g. `GET /api/search`.
  + What the endpoint returns: note bodies, titles, snippets, files or counts.
  + Name of the handler or query function to check.
- **Processing steps:**
  + Read the permission layer (`can_read`, `can_edit`, role dependency) and the rules in `docs/project_spec.md`: author, manager, visibility, shares.
  + Find every place the endpoint reads notes, including joins, snippets, counts and exports.
  + For collections, apply the shared permission filter inside the database query, never after fetching rows.
  + For single notes, call `can_read` or `can_edit` before touching the content.
  + Add the endpoint to the parametrized permission test. Cover manager and member against private and shared notes, own and others'.
  + Assert that forbidden notes are absent from results, snippets, counts, error messages and exported files.
  + Run the matrix and fix every failure at the shared layer, not in the endpoint.
- **Output format:**
  + Table-free list: endpoint, where the filter was applied, test cases added.
  + Matrix result as passed/failed counts.
  + Any leak found, with the exact role and note that exposed it.
- **Constraints:**
  + Do not duplicate permission logic in handlers.
  + Do not filter after the query. This breaks pagination and leaks counts.
  + Do not change the permission rules. Raise a rule change as an open question.
  + A new endpoint that returns notes is not done until it is in the matrix.
