# Team Note-Taking Tool — Technical Specification

**Status:** Draft v1 (from requirements interview)
**Date:** 2026-12-13
**Owner:** Engineering manager of a 5-person project team

---

## 1. Overview

A self-hosted, browser-based note-taking tool for a manager and a team of 5. It is used for **meeting notes** and as a **project knowledge base**. Notes are written in Markdown, organized with folders and tags, and searchable. Access is role-based, and users sign in with Google or Microsoft SSO.

### Goals
- One shared, searchable place for meeting notes and project knowledge.
- Manager has full visibility. Team members see only their own notes and notes shared with them.
- Simple enough to build and run in a 1–2 week MVP.

### Non-Goals (v1)
- Native mobile or desktop apps, and offline editing.
- Slack/Teams, calendar, and AI-summary integrations.
- Task/action-item tracking and @mentions. These were not selected.
- Audit logging.

---

## 2. Users and Roles

| Role | Count | Permissions |
|---|---|---|
| **Manager** | 1 | Full access to all notes (read, edit, delete, share). Manages users and roles. |
| **Member** | 5 | Create notes. Read and edit their own notes. Read notes shared with them (and edit where granted). |

### Visibility model
Each note has a `visibility`:
- `private`: author and manager only.
- `shared`: visible to all team members.
- *(Optional)* per-user sharing to specific members.

The manager can read every note regardless of visibility.

---

## 3. Functional Requirements

### 3.1 Notes (MVP)
- **FR-1** Create, read, update, and delete notes.
- **FR-2** Markdown editor with live preview. Supports headings, lists, checkboxes, code blocks, tables, and links.
- **FR-3** Each note has a title, body, author, created/updated timestamps, folder, tags, and visibility.
- **FR-4** Autosave while editing.

### 3.2 Organization (MVP)
- **FR-5** Folders (nested) to group notes, such as by project area or meeting series.
- **FR-6** Free-form tags. Notes can be filtered by tag and by folder.

### 3.3 Templates (MVP)
- **FR-7** Create reusable note templates (e.g. Meeting Notes, Decision Record, 1:1).
- **FR-8** Create a new note from a template. Ship with 2–3 default templates.
- **FR-9** Only the manager can create or edit shared templates.

### 3.4 Search (MVP)
- **FR-10** Full-text search over titles and bodies, with results ranked and snippets highlighted.
- **FR-11** Search results respect permissions. Users never see notes they cannot access.

### 3.5 Authentication and Access Control (MVP)
- **FR-12** Sign in via SSO (Google and/or Microsoft OAuth/OIDC).
- **FR-13** Only allow-listed email addresses or domains can sign in. The manager assigns roles.
- **FR-14** Server-side enforcement of permissions on every API request.

### 3.6 Version History (MVP)
- **FR-15** Every save creates a version snapshot (debounced).
- **FR-16** Users can view the version list, diff against the current version, and restore a previous version.

### 3.7 Export (MVP)
- **FR-17** Export a single note as Markdown (`.md`).
- **FR-18** Export a single note as PDF.

### 3.8 Real-time Collaboration (Phase 2)
- **FR-19** Multiple users can edit the same note simultaneously with live cursors/presence.
- **FR-20** Conflict-free merging (CRDT, e.g. Yjs, or operational transform).

> **Scope note:** Real-time editing was requested, but the target is a 1–2 week lean MVP. The MVP therefore ships with single-editor notes, using last-write-wins with a "someone else is editing" warning. Real-time collaboration is planned for Phase 2. To avoid rework, store notes as a document model that can later move to CRDT.

---

## 4. Non-Functional Requirements

| Area | Requirement |
|---|---|
| **Deployment** | Self-hosted on the manager's machine or an internal server. Runs from a single command (e.g. Docker Compose). |
| **Responsiveness** | Responsive web UI, usable on phone and desktop browsers. Requires a connection (no offline mode). |
| **Scale** | ~6 users, up to ~10,000 notes. Search results in under 500 ms. |
| **Security** | HTTPS, secure session cookies, CSRF protection, Markdown output sanitized against XSS, secrets in environment variables. |
| **Privacy** | Private notes are never exposed to other members through the API, search, or export. |
| **Data durability** | Daily automated backup of the database, with documented restore steps. |
| **Browser support** | Current versions of Chrome, Edge, Safari, and Firefox. |
| **Accessibility** | Keyboard-navigable and reasonable contrast (WCAG AA as a target). |

---

## 5. Proposed Architecture

The stack was left to my judgment, with a preference for simplicity and self-hosting. It is a proposal and can be changed.

- **Frontend:** Single-page app (React + Vite), Markdown editor (CodeMirror), `markdown-it` renderer with sanitization.
- **Backend:** Python FastAPI REST API.
- **Database:** SQLite (with FTS5 for full-text search) for the MVP. It can move to Postgres if scale grows.
- **Auth:** OAuth/OIDC via Google and/or Microsoft, with server-side sessions.
- **Export:** Markdown is served directly. PDF is rendered server-side (e.g. WeasyPrint).
- **Packaging:** Docker Compose with a reverse proxy for TLS.

### Data model (draft)

```
User        (id, email, name, role[manager|member], created_at)
Folder      (id, name, parent_id, owner_id)
Note        (id, title, body_md, author_id, folder_id, visibility[private|shared],
             template_id?, created_at, updated_at)
Tag         (id, name)
NoteTag     (note_id, tag_id)
NoteShare   (note_id, user_id, can_edit)           -- optional per-user sharing
NoteVersion (id, note_id, body_md, title, editor_id, created_at)
Template    (id, name, body_md, created_by)
```

### API surface (draft)

| Method | Path | Purpose |
|---|---|---|
| GET | `/auth/login`, `/auth/callback`, `/auth/logout` | SSO flow |
| GET/POST | `/api/notes` | List (filter by folder/tag/visibility), create |
| GET/PUT/DELETE | `/api/notes/{id}` | Read, update, delete |
| GET | `/api/notes/{id}/versions` | List versions |
| POST | `/api/notes/{id}/versions/{vid}/restore` | Restore a version |
| GET | `/api/notes/{id}/export?format=md\|pdf` | Export |
| GET | `/api/search?q=` | Full-text search |
| GET/POST/PUT/DELETE | `/api/folders`, `/api/tags`, `/api/templates` | Organization and templates |
| GET/PUT | `/api/users` | Manager-only user and role management |

---

## 6. Phasing and Timeline

### Phase 1 — Lean MVP (1–2 weeks)
1. Project scaffold, SSO login, roles, allow-list.
2. Notes CRUD with Markdown editor, autosave, folders, tags, visibility.
3. Full-text search with permission filtering.
4. Templates (defaults plus manager-managed).
5. Version history with restore.
6. Markdown and PDF export.
7. Docker Compose packaging and backup script.

### Phase 2 — Collaboration
- Real-time co-editing and presence (Yjs or similar).
- Per-user sharing UI refinements.

### Future / Backlog (not selected)
- Action items with assignees and due dates, @mentions.
- Slack/Teams notifications, calendar linking, AI meeting summaries.
- Audit log, offline/PWA support.

---

## 7. Acceptance Criteria (MVP)

- A team member can sign in with SSO and cannot access the app if their email is not allow-listed.
- A member can create a note from a template, tag it, file it in a folder, and mark it private or shared.
- A member cannot see another member's private notes in lists, search, direct URLs, or export. The manager can.
- Searching a keyword returns matching notes the user is permitted to see, with highlighted snippets.
- Editing a note creates versions, and an earlier version can be restored.
- A note can be exported to valid `.md` and `.pdf` files.
- The app loads and is usable on a phone-sized browser.
- The whole system starts with one command and a documented `.env` configuration.

---

## 8. Open Questions

1. **SSO provider:** Google, Microsoft, or both? Which domain should be allow-listed?
2. **Real-time editing:** Is deferring it to Phase 2 acceptable, or should the timeline be extended?
3. **Per-user sharing:** Is "private / shared with whole team" enough, or do you need sharing with specific people?
4. **Hosting:** Will the server be reachable only on a local machine, or on a network or VPN so teammates can connect?
5. **Data retention:** Should deleted notes go to a trash with recovery, and for how long are versions kept?
6. **Folder permissions:** Should folders carry visibility, or only individual notes?
