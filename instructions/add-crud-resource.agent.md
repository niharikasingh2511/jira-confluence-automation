- Workflow: add one resource (notes, folders, tags, templates, users) as a FastAPI CRUD endpoint plus its React screen, following the backlog pattern in `docs/backlog.md`.
- **Input format:**
  + Resource name in singular snake_case, e.g. `folder`.
  + Fields as `name:type[:required|optional]`, e.g. `parent_id:int:optional`.
  + Access rule per operation: `any-user`, `author-or-manager` or `manager-only`.
  + Backlog line(s) being implemented, quoted from `docs/backlog.md`.
  + If any item is missing, ask for it. Do not guess fields or access rules.
- **Processing steps:**
  + Read the matching spec requirement (`FR-n`) in `docs/project_spec.md` and the existing resources in `backend/` and `frontend/`. Copy their structure.
  + Add the model and a migration with the migration tool. Never edit the database by hand.
  + Add request and response schemas. Keep input schemas separate from output schemas.
  + Add the router at `/api/[resources]` with list, create, read, update and delete. Register it in the app.
  + Protect every operation with the shared permission dependency (`can_read`, `can_edit`, role check). Never write an inline check.
  + Add the frontend API client functions, then the list and form components, using the existing base layout and error handling.
  + Add backend tests: success path, validation error, 401, 403 and 404 for each operation.
  + Tick the finished lines in `docs/backlog.md`.
- **Output format:**
  + Files created or changed, grouped as migration, backend, frontend, tests.
  + Test command run and its result.
  + Backlog lines ticked, and any line left open with the reason.
- **Constraints:**
  + One resource per run.
  + Write no custom permission logic. Use the shared permission layer only.
  + Return 403 for forbidden and 404 for missing. Do not leak that a private record exists.
  + No new dependency without asking.
  + Do not report done until the tests pass. If they fail, show the failing output.
