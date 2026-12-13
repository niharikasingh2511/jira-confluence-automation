# Status Report: Team Note-Taking Tool

**Reporting period:** 2026-12-07 to 2026-12-13
**Author:** Niharika Singh
**Overall status:** 🟡 At risk

---

## 1. Summary

The MVP is about 60% complete and the core note, folder, and tag features are working. The SSO provider is still undecided, which blocks the login work and puts the end-of-week-2 target at risk. I need a decision on Google vs. Microsoft by 2026-12-16.

## 2. Progress This Period

### Completed
- Project scaffold (React + Vite frontend, FastAPI backend, SQLite) running locally with Docker Compose.
- Notes CRUD with Markdown editor, live preview, and autosave.
- Nested folders and free-form tags, with filtering by both.
- Private/shared visibility enforced on every API request.

### In progress
- Full-text search with permission filtering (SQLite FTS5) — 50% complete
- Note templates, including default Meeting Notes and Decision Record — 30% complete
- Version history and restore — 20% complete, expected 2026-12-18

## 3. Milestones

| Milestone | Due date | Status | Notes |
|---|---|---|---|
| Scaffold and notes CRUD | 2026-12-10 | Done | Finished on schedule |
| SSO login and roles | 2026-12-14 | At risk | Blocked on provider decision |
| Search and templates | 2026-12-17 | On track | Search is half done |
| Version history, export, packaging | 2026-12-23 | On track | Export work not yet started |

## 4. Risks and Issues

| # | Type | Description | Impact | Owner | Mitigation / Next step |
|---|---|---|---|---|---|
| 1 | Issue | SSO provider and allowed email domain are not decided | High | Manager | Decision requested by 2026-12-16. Meanwhile, building against a mock OIDC provider. |
| 2 | Risk | Real-time editing was requested, but the MVP ships single-editor notes | Med | Niharika | Show a "someone else is editing" warning. Store notes in a model that can move to a CRDT in Phase 2. |
| 3 | Risk | PDF export may render tables poorly | Low | Niharika | Test WeasyPrint on a sample note early next week. |

## 5. Next Period Plan

- Finish full-text search with highlighted snippets — Niharika
- Finish templates and manager-only template editing — Niharika
- Complete version list, diff, and restore — Niharika
- Integrate real SSO once the provider is chosen — Niharika

## 6. Decisions and Help Needed

- Choose the SSO provider (Google, Microsoft, or both) and the allowed email domain — Manager — needed by 2026-12-16
- Confirm that deferring real-time editing to Phase 2 is acceptable — Manager — needed by 2026-12-16

## 7. Metrics

| Metric | Target | Actual | Trend |
|---|---|---|---|
| MVP features complete | 7 of 7 | 4 of 7 | ↑ |
| Search response time | < 500 ms | 180 ms (1,000 test notes) | → |
| Open bugs | < 5 | 3 | ↓ |
