# Implementation Backlog: Team Note-Taking Tool

Source: [project_spec.md](project_spec.md) (Draft v1). Scope: **Phase 1 lean MVP only**.

**Decisions used for this backlog**
- SSO: **Google only** (OIDC). Microsoft is out of scope.
- Order within each phase follows the spec's Phase 1 list.
- Phase 2 (real-time collaboration) is excluded. Notes are stored so they can move to a CRDT later.

**Key:** Priority **P0** = MVP blocker, **P1** = needed for MVP acceptance, **P2** = polish. Size **S** ≈ under half a day, **M** ≈ up to 1 day, **L** ≈ 1–2 days. `FR-n` and `NFR` refer to spec requirements.

---

## Phase 1: Setup

- [ ] **P0 · S** Create the repo layout: `frontend/`, `backend/`, `deploy/`, `docs/` [Issue #1](https://github.com/niharikasingh2511/jira-confluence-automation/issues/1)
- [ ] **P0 · M** Scaffold the backend: FastAPI app, config loading from environment variables, health endpoint
- [ ] **P0 · M** Scaffold the frontend: React + Vite, router, API client wrapper, base layout
- [ ] **P0 · M** Set up SQLite access and a migration tool (e.g. Alembic)
- [ ] **P0 · M** Create the initial schema: User, Folder, Note, Tag, NoteTag, NoteVersion, Template
- [ ] **P1 · S** Add the optional NoteShare table (can_edit) so per-user sharing needs no later migration
- [ ] **P0 · S** Create an FTS5 virtual table for note titles and bodies, with sync triggers
- [ ] **P1 · S** Add linting and formatting (ruff, ESLint, Prettier) and pre-commit hooks
- [ ] **P1 · S** Add a `.env.example` listing every setting, and a `.gitignore` that excludes `.env` and the database file
- [ ] **P1 · S** Add a seed script that creates the manager user and the default templates — Approach 3
- [ ] **P2 · S** Add a CI workflow that runs lint and tests on every push

## Phase 2: Core Features

### 2.1 Authentication and access control (FR-12 to FR-14)
- [ ] **P0 · L** Implement the Google OIDC login flow: `/auth/login`, `/auth/callback`, `/auth/logout`
- [ ] **P0 · M** Add server-side sessions with secure, HttpOnly, SameSite cookies
- [ ] **P0 · S** Add CSRF protection for all state-changing requests
- [ ] **P0 · M** Enforce the email/domain allow-list at login, and reject others with a clear message
- [ ] **P0 · M** Add a reusable permission layer: `can_read(note, user)` and `can_edit(note, user)` covering author, manager, visibility and shares
- [ ] **P0 · S** Add a role dependency that restricts manager-only endpoints
- [ ] **P1 · M** Build `/api/users` (GET/PUT) for the manager to list users and assign roles
- [ ] **P1 · M** Build the manager's user and allow-list management screen

### 2.2 Notes and editor (FR-1 to FR-4)
- [ ] **P0 · M** Build `/api/notes` (list, create) and `/api/notes/{id}` (read, update, delete) with permission checks — Approach 3
- [ ] **P0 · M** Add list filters for folder, tag and visibility
- [ ] **P0 · L** Build the editor page with CodeMirror and live preview (headings, lists, checkboxes, code blocks, tables, links)
- [ ] **P0 · S** Render Markdown with `markdown-it` and sanitize the output against XSS
- [ ] **P0 · M** Add debounced autosave with a visible "saved" and "saving" state
- [ ] **P1 · M** Add a "someone else is editing" warning and last-write-wins handling using `updated_at`
- [ ] **P1 · M** Build the note list view with title, author, updated time and visibility badge
- [ ] **P1 · S** Add a visibility toggle (private or shared) to the editor

### 2.3 Folders and tags (FR-5, FR-6)
- [ ] **P0 · M** Build `/api/folders` CRUD with nesting and cycle prevention
- [ ] **P0 · M** Build the folder tree sidebar with create, rename, move and delete
- [ ] **P0 · M** Build `/api/tags` and tag assignment on notes
- [ ] **P1 · S** Add tag input with autocomplete in the editor
- [ ] **P1 · S** Add tag and folder filters to the note list

### 2.4 Search (FR-10, FR-11)
- [ ] **P0 · M** Build `/api/search?q=` using FTS5 with ranking and highlighted snippets — Approach 3
- [ ] **P0 · M** Filter search results by permission inside the query, not after it
- [ ] **P1 · M** Build the search UI with a results list and highlighted snippets
- [ ] **P1 · S** Handle special characters and empty queries safely

### 2.5 Templates (FR-7 to FR-9)
- [ ] **P0 · M** Build `/api/templates` CRUD, with create and edit limited to the manager
- [ ] **P0 · S** Ship default templates: Meeting Notes, Decision Record, 1:1
- [ ] **P0 · M** Add "New note from template" to the UI
- [ ] **P1 · M** Build the manager's template management screen

### 2.6 Version history (FR-15, FR-16)
- [ ] **P0 · M** Create a version snapshot on save, debounced so rapid autosaves collapse into one
- [ ] **P0 · S** Build `GET /api/notes/{id}/versions`
- [ ] **P0 · M** Build `POST /api/notes/{id}/versions/{vid}/restore`, which also records a new version
- [ ] **P1 · M** Build the version list panel with a diff view against the current text
- [ ] **P2 · S** Add a version retention setting (open question #5)

### 2.7 Export (FR-17, FR-18)
- [ ] **P0 · S** Build Markdown export through `/api/notes/{id}/export?format=md`
- [ ] **P0 · M** Build PDF export with WeasyPrint, using the same sanitized HTML as the preview
- [ ] **P1 · S** Add Export buttons to the editor, with sensible file names
- [ ] **P1 · S** Apply permission checks to export, so private notes never leak

## Phase 3: Integration

- [ ] **P0 · M** Connect the frontend to the real backend: session handling, CSRF token, error and 401/403 handling
- [ ] **P0 · M** Add a login page, a "not allowed" page and logout in the UI
- [ ] **P0 · L** Write Dockerfiles and a Docker Compose file for backend, frontend and database volume
- [ ] **P0 · M** Add a reverse proxy (e.g. Caddy) for HTTPS and route `/api` and `/auth` to the backend
- [ ] **P0 · M** Run the app with a single command using only `.env` settings
- [ ] **P1 · M** Write the daily backup script (SQLite online backup) and schedule it from a container or cron
- [ ] **P1 · M** Write and test a restore script from a backup file
- [ ] **P1 · M** Make the layout responsive for phone-sized screens (sidebar collapses, editor and preview stack)
- [ ] **P2 · S** Add security headers (CSP, HSTS, X-Content-Type-Options)
- [ ] **P2 · M** Run an accessibility pass: keyboard navigation, focus states, contrast to WCAG AA

## Phase 4: Testing

- [ ] **P0 · M** Set up backend tests (pytest) with a temporary database and a fake logged-in user fixture
- [ ] **P0 · L** Write a permission test matrix covering manager and member across private, shared, own and others' notes, for list, read, edit, delete, search and export — Approach 3
- [ ] **P0 · M** Test that a non-allow-listed email cannot sign in
- [ ] **P0 · M** Test that XSS payloads in Markdown are sanitized in the preview and in PDF export — Approach 3
- [ ] **P1 · M** Test the version snapshot, debounce and restore behavior — Approach 3
- [ ] **P1 · M** Test search ranking, snippets and permission filtering — Approach 3
- [ ] **P1 · S** Test CSRF rejection on state-changing requests
- [ ] **P1 · M** Write frontend component tests for the editor, autosave state and folder tree — Approach 3
- [ ] **P1 · L** Write end-to-end tests (Playwright) for: login, create from template, tag, file, share, search, edit, restore, export — Approach 3
- [ ] **P1 · M** Check search speed with 10,000 generated notes (target under 500 ms) — Approach 3
- [ ] **P1 · S** Check the app in current Chrome, Edge, Safari and Firefox, and on a phone-sized viewport — Approach 2
- [ ] **P1 · S** Test a backup and restore round trip on a clean machine
- [ ] **P1 · M** Walk through every acceptance criterion in spec section 7 and record the result — Approach 2

## Phase 5: Documentation

- [ ] **P0 · M** Write a README with a quick start: clone, fill `.env`, run one command
- [ ] **P0 · M** Document every `.env` setting, including Google OAuth client ID and secret, allowed domain and session secret
- [ ] **P0 · S** Write a Google Cloud OAuth setup guide, including redirect URIs
- [ ] **P1 · M** Write backup and restore documentation with tested steps
- [ ] **P1 · S** Write a short user guide: notes, folders, tags, templates, sharing, versions, export
- [ ] **P1 · S** Write a short manager guide: allow-list, roles and shared templates
- [ ] **P2 · S** Document the API (use FastAPI's generated OpenAPI docs and link them)
- [ ] **P2 · S** Write architecture notes, including how the note model can move to a CRDT in Phase 2
- [ ] **P1 · S** Record decisions on the remaining open questions in the spec (hosting, retention, folder permissions)

---

## Open questions that affect the backlog

- **Hosting (Q4):** local machine versus network or VPN decides the TLS approach in Phase 3.
- **Retention (Q5):** trash and version retention are not in the backlog yet beyond one P2 setting.
- **Folder permissions (Q6):** the backlog assumes only notes carry visibility, not folders.
- **Per-user sharing (Q3):** the table is created, but no sharing UI is planned for the MVP.
