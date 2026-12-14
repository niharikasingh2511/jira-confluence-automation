# Implementation Plan: Jira/Confluence Automation MVP

- **Branch**: `[001-jira-confluence-mvp]` *(proposed identifier)*
- **Date**: 2026-12-14
- **Spec**: [specification.md](./specification.md)
- **Constitution**: [constitution.md](./constitution.md)

> This plan is based on proposed defaults, not confirmed stakeholder
> requirements. Complete the Phase 0 approval gate before implementing
> integrations or external writes.

## Summary

Deliver a single-organization web application for Admins and Operators to
connect one Jira Cloud site and one Confluence Cloud site, create Jira issues
and Confluence pages from guided forms or published templates, add a Jira
remote link to a Confluence page, and review run outcomes.

The implementation uses TypeScript, React 18 with Vite, Node.js with Express,
and PostgreSQL 15. Build the application as a small web/API/database
deployment, isolate it from the existing `team-notes/` project, and place all
external writes behind server-side authorization, preview/confirmation,
request-ID deduplication, and durable run recording.

## Technical Context

| Area | Plan |
|---|---|
| Frontend | React 18 + Vite + TypeScript |
| Backend | Node.js + Express + TypeScript |
| Database | PostgreSQL 15 with versioned migrations and persistent storage |
| Local/initial deployment | Docker Compose for web, API, and database; TLS is terminated by the host's reverse proxy |
| Atlassian target | One Jira Cloud site and one Confluence Cloud site |
| Application identity | Organization's existing OIDC provider; Admin and Operator roles |
| Atlassian identity | Admin-managed OAuth 2.0 3LO integration identity per product |
| Secrets | OAuth tokens encrypted at rest; encryption key supplied outside source control |
| Integrations | Supported Atlassian Cloud APIs only; exact scopes and client libraries selected during Phase 0 |
| Tests | Deterministic unit/service mocks, PostgreSQL integration tests, and smoke tests against dedicated non-production Atlassian sites |
| Capacity target | Up to 10 users, 100 runs/day, five concurrent runs |
| Performance target | App-only requests below two seconds at p95, excluding Atlassian latency |
| Reliability | 30-second external request timeout; safe read retries only; ambiguous writes become uncertain |

Do not introduce a workflow engine, background scheduler, multi-tenant model,
or additional deployable service for the MVP. Select an OIDC library,
Atlassian API approach, runtime validation, database migration tool, and
Markdown conversion/sanitization approach during Phase 0 after checking
compatibility with the supported Cloud APIs.

## Constitution Check

| Principle | Plan gate |
|---|---|
| Safe, explicit automation | Every external write has a preview and explicit confirmation; previews expire after five minutes. |
| Secure integration | OIDC and role checks are server-side. Tokens are encrypted and never sent to the browser or written to logs. Use least-privilege Atlassian scopes. |
| Reliable external operations | Persist run intent before a write; deduplicate the same request ID; never automatically retry an ambiguous write. Show uncertain outcomes and a reconciliation path. |
| Clear contracts | Define and review the browser/API contract, database schema, error model, and provider boundaries before completing implementation. |
| Verified behavior | Use mocks for failure paths, PostgreSQL integration tests, and non-production Cloud smoke tests. Never use production credentials or data in automated tests. |
| Observable and usable | Include run correlation IDs, redacted structured logs, health checks, keyboard accessibility, and responsive layouts. |
| Simplicity | Keep the MVP to the web app, API, and database. Use direct framework patterns and avoid speculative abstractions. |

**Gate result**: The proposed architecture is consistent with the constitution.
Phase 0 remains a blocking gate because the product decisions, IdP
configuration, Atlassian Cloud app registration/scopes, and test sites are
proposals or dependencies rather than confirmed inputs.

## Repository Boundary and Proposed Structure

The repository already contains an unrelated `team-notes/` project. Keep the
Jira/Confluence application in a separate `jira-confluence/` subtree; do not
modify `team-notes/` as part of this plan. Confirm this placement in Phase 0.

```text
spec/
  constitution.md
  specification.md
  clarify.md
  plan.md
jira-confluence/
  package.json
  apps/
    web/                 # React/Vite user interface
    api/                 # Express API and Atlassian integration
  infra/
    compose.yaml
    db/
      migrations/
  tests/
    e2e/
```

Keep shared contracts documented at the API boundary rather than creating a
third application package unless implementation demonstrates a concrete need.
Keep provider-specific behavior inside the API integration boundary.

## Phases and Milestones

### Phase 0 — Confirm Decisions and Integration Contracts

**Goal**: Turn the proposed assumptions in the spec into approved inputs and
remove external-service unknowns before implementation.

**Work**

- Review and approve or revise the proposed MVP workflows, user model,
  permissions, 90-day history retention, scale targets, and deployment model.
- Confirm the separate `jira-confluence/` application boundary.
- Confirm the organization OIDC provider, group/allow-list mapping, and
  development callback URLs.
- Register non-production Jira Cloud and Confluence Cloud test sites and
  obtain app credentials and authorized integration identities.
- Verify Jira issue creation, project/issue-type metadata, and remote-link
  behavior against official Cloud API documentation and the non-production
  sites.
- Verify Confluence Cloud page creation and the supported Markdown-to-page
  representation.
- Select minimum OAuth scopes, token/key management, runtime versions,
  validation/migration libraries, and frontend/API test tools.
- Define the API contract, error categories, run states, request-ID behavior,
  and migration/backup procedure.

**Milestone M0 — Planning Ready**

- Owner has approved or edited the proposed decisions in
  [clarify.md](./clarify.md).
- Atlassian app registrations, least-privilege scopes, OIDC configuration,
  non-production test sites, and test identities are available.
- The source-tree boundary, dependency choices, API contract, and security
  approach are recorded.

**Exit gate**: Do not start implementation of external writes until M0 is
complete.

### Phase 1 — Application and Database Foundation

**Depends on**: M0.

**Goal**: Create a reproducible, isolated application foundation.

**Work**

- Scaffold the proposed web, API, and infrastructure layout under
  `jira-confluence/` using TypeScript.
- Add Docker Compose services for the frontend, Express API, and PostgreSQL
  15, with persistent database storage and health checks.
- Add environment-specific configuration examples without secret values.
- Add reviewed, versioned migrations for application users/roles,
  integration-connection metadata, templates/versions, run records, and
  external-record references.
- Add OIDC sign-in and server-side Admin/Operator authorization from the
  approved IdP group or allow-list.
- Establish API validation, a consistent safe error response, and request
  correlation IDs.
- Add basic automated checks, formatting/type checks, and test commands.

**Milestone M1 — Deployable Foundation**

- A developer can start the app and PostgreSQL with the documented command.
- Database data survives service restarts; migrations can be applied and
  reviewed independently.
- OIDC sign-in and role-denial tests pass.
- No Atlassian token or external write is needed for the app to start.

### Phase 2 — Secure Atlassian Connections and Resource Discovery

**Depends on**: M1 and approved Cloud app registration from M0.

**Goal**: Allow Admins to connect the two Atlassian products and let Operators
choose only resources visible to the shared integration identities.

**Work**

- Implement separate Jira and Confluence OAuth 2.0 3LO authorization flows,
  including callback validation, state/CSRF protection, refresh-token
  rotation, revocation, and reconnection states.
- Encrypt tokens at rest using a runtime-supplied key; document key rotation
  and re-encryption. Keep token values out of the frontend, errors, and logs.
- Add Admin-only connection setup, validation, status, and revocation UI.
- Add paginated project, issue-type, and Confluence-space discovery through
  supported APIs.
- Implement bounded timeouts, safe read retries, rate-limit handling, and
  sanitized provider errors.
- Keep provider clients behind the backend boundary; test them with
  deterministic fixtures and non-production sites.

**Milestone M2 — Connected Non-Production Environment**

- Admins can authorize, validate, and revoke both connections.
- Operators can see only projects, issue types, and spaces available to the
  integration identities.
- Expired/revoked/insufficient-access states are visible and actionable.
- Tests verify pagination, refresh/revocation handling, and secret redaction.
- No production credentials or data are used.

### Phase 3 — Shared Templates and Jira Issue Creation

**Depends on**: M2.

**Goal**: Deliver the first confirmed external write, with the run-safety
mechanisms in place before submission is enabled.

**Work**

- Build Admin-managed shared templates with create, edit, publish, and retire
  operations. Create immutable versions and let Operators use published
  versions only.
- Limit template values to named operator-filled fields; reject missing
  required values and do not execute scripts or expressions.
- Discover Jira project/issue-type metadata and supported required fields.
  Support project, issue type, summary, description, priority, assignee, and
  labels; block projects that require unsupported fields.
- Implement an issue form and final-value preview, valid for five minutes.
  Any edit invalidates the preview; recheck authorization and target metadata
  before submission.
- Persist a run intent before submission; bind confirmation to a unique
  request ID and return the same run for duplicate submissions with that ID.
- Submit only after confirmation. A timeout after a potentially accepted
  write becomes uncertain and is never automatically retried.
- Display the Jira issue key/URL when returned and a safe error category,
  correction step, and correlation ID for failures.

**Milestone M3 — Jira Issue MVP**

- A permitted Operator creates one supported issue from a form or published
  template in the non-production site.
- Missing/unsupported required fields and expired previews block submission.
- Replaying the same request ID does not issue another external write.
- Tests cover authorization, provider rejection, rate limiting, database
  unavailability, and ambiguous write timeout/reconciliation.

### Phase 4 — Confluence Pages and Markdown Templates

**Depends on**: M3's shared preview, run, template, and error-handling
components; M2 Confluence connection.

**Goal**: Create root-level Confluence pages using the supported Markdown
subset and shared templates.

**Work**

- Implement page title/body entry and published-template selection.
- Support headings, paragraphs, emphasis, links, ordered/unordered lists,
  blockquotes, inline code, and fenced code blocks.
- Reject raw HTML, macros, attachments, and missing template fields before
  submission; sanitize and render content safely in previews.
- Convert supported Markdown to the approved Confluence Cloud page
  representation.
- Reuse the preview expiry, authorization recheck, request-ID deduplication,
  durable run intent, and uncertain-write behavior from Phase 3.

**Milestone M4 — Confluence Page MVP**

- An Operator creates a supported page in the root of an accessible space.
- The preview matches the content sent to Confluence.
- Unsupported content, denied access, and uncertain writes are handled without
  success-shaped fallbacks.
- Security tests cover unsafe HTML and externally returned content.

### Phase 5 — Jira-to-Confluence Remote Linking

**Depends on**: M2 resource discovery and M3's safe-write framework. This
phase does not require the app to create either record; Operators may select
existing accessible records.

**Goal**: Add a one-way Jira remote link to an existing Confluence page.

**Work**

- Let the Operator select an accessible Jira issue and Confluence page.
- Preview the Jira issue, destination page URL, and intended remote link.
- Confirm, recheck permissions, and create the link through the supported Jira
  Cloud API.
- Do not edit the Confluence page or add unlinking in the MVP.
- Treat a lost response after a potentially successful link as uncertain and
  provide the reconciliation action.

**Milestone M5 — Linking MVP**

- The confirmed link is visible from the Jira issue and the application run
  result.
- Duplicate request IDs do not create repeated link operations.
- Permissions, rejection, timeout, and uncertain outcomes are covered by
  acceptance tests.

### Phase 6 — Run History, Retention, and Recovery

**Depends on**: M3's durable run record and the write behavior in Phases 3–5.

**Goal**: Give users a trustworthy record of operations and safe recovery
options.

**Work**

- Build run-list and run-detail views with Operator-own-run and Admin-all-run
  access rules.
- Display status, action, safe summary, correlation ID, and returned external
  record references; do not store full request/response bodies.
- Support reconciliation of uncertain runs by attaching a verified record
  reference or closing as unresolved with a duplicate-risk warning. Do not
  mark an unresolved run successful.
- Add 90-day retention cleanup and de-identification of deactivated users'
  run records.
- On recovery, mark runs stuck in `running` beyond their lease as uncertain.
- Verify DB unavailability prevents writes and that outcomes not persisted
  after a remote write are reconciled as uncertain.

**Milestone M6 — Operationally Trustworthy Runs**

- Operators see only their own history; Admins see all history.
- Uncertain, failed, and successful outcomes are distinguishable and
  actionable.
- Expired history is deleted; deactivated users are represented without
  retaining unnecessary identity data.
- Recovery and retention tests pass.

### Phase 7 — Release Hardening and Deployment

**Depends on**: M3–M6.

**Goal**: Verify the full MVP against the constitution and prepare the
self-hosted release.

**Work**

- Run full authorization, secret-handling, HTML/content-safety, and failure
  path tests.
- Run end-to-end acceptance tests against deterministic mocks and dedicated
  non-production Jira/Confluence sites.
- Verify the assumed capacity (10 users, 100 runs/day, five concurrent runs)
  and p95 app-only latency below two seconds.
- Verify keyboard navigation and WCAG 2.1 AA for critical workflows across
  the latest stable Chrome, Edge, Firefox, and Safari on desktop and mobile.
- Test clean startup, health checks, database persistence, versioned
  migrations, backup, restore, and documented secret/key rotation.
- Document runtime configuration, single-host Docker Compose deployment,
  reverse-proxy TLS assumptions, backup/restore, connection recovery, and
  operational support using run correlation IDs.

**Milestone M7 — MVP Release Candidate**

- All acceptance criteria and applicable constitution checks pass.
- No production credentials/data are used in automated tests.
- Backup restore meets the proposed 24-hour RPO and four-hour RTO.
- All images/services start from documented instructions, secrets remain
  outside source control, and operational procedures are reviewed.

## Cross-Phase Dependencies and Release Gates

1. **M0 blocks integration setup and external writes.** Owner approval,
   OAuth scopes, OIDC configuration, and non-production sites must be ready.
2. **M1 blocks all later phases.** Authentication, role enforcement,
   migrations, and the isolated deployment foundation are prerequisites.
3. **M2 blocks every external write.** Both connections and resource discovery
   must be validated before issue/page/link workflows begin.
4. **Safe-write controls block each write independently.** Preview expiry,
   confirmation, authorization checks, durable run intent, request-ID
   deduplication, and uncertain-outcome handling must pass before enabling
   that write.
5. **M3 and M4 are independent P1 workflows after M2.** M5 is P2 and can
   proceed once resource discovery and the safe-write framework are ready.
6. **M6 and M7 gate release.** Run history, retention, recovery, security,
   accessibility, performance, and deployment checks must pass before the
   MVP is considered releasable.

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Proposed product workflows do not match actual needs | Make Phase 0 owner approval a hard gate; keep the spec and plan easy to revise. |
| Jira projects require unsupported/custom fields | Discover required metadata; block creation with a clear explanation instead of silently dropping fields. |
| OAuth scopes or provider behavior differ from assumptions | Verify against official Cloud API documentation and non-production sites before implementation. |
| A remote write succeeds but its response is lost | Persist intent, use request IDs, mark the run uncertain, and require reconciliation rather than an automatic retry. |
| Credentials or project content leak through diagnostics | Encrypt tokens, redact provider payloads, and test logs/responses for secrets and content bodies. |
| Existing `team-notes/` work is accidentally changed | Keep all app code and Compose configuration under `jira-confluence/`; review file scope at each milestone. |
| Backup/recovery targets are not operationally achievable | Exercise restore early in Phase 7 and revise the proposed RPO/RTO with the owner before release. |

## Complexity Tracking

No constitution violations are proposed. The application remains one web
client, one API, and one database; the web and API are separate deployable
components required by the specified stack. Do not add a shared package,
background worker, scheduler, microservice, or abstraction layer unless a
specific MVP requirement demonstrates the need.

The OAuth token vault, run reconciliation, and Markdown sanitization/conversion
are necessary security and reliability work, not optional general-purpose
frameworks. Their implementation choices must be justified and reviewed in
Phase 0.

## Definition of MVP Complete

The MVP is complete only when M7 passes, all P1 and P2 user stories in the
specification are accepted, every external write follows the safe-write gate,
run history and retention work as specified, and the owner has approved the
proposed product assumptions.
