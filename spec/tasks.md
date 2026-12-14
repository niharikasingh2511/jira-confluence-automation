# Tasks: Jira/Confluence Automation MVP

- **Input**: [specification.md](./specification.md) and [plan.md](./plan.md)
- **Constitution**: [constitution.md](./constitution.md)
- **Branch**: `[001-jira-confluence-mvp]` *(proposed identifier)*

> T001 is complete: the owner approved the proposed MVP baseline. T002-T048
> remain unchecked. Do not implement Atlassian writes before the remaining
> Phase 0 gates and safe-write gates pass.

## Task Format

- Each task has a stable ID, an optional `[P]` marker where it can be done in
  parallel, and a user-story label for user-story phases.
- Acceptance criteria define the task's completion evidence.
- Dependencies refer to task IDs; complete all dependencies before starting
  the task.
- Tests are included where required by the specification and constitution.

## Phase 0: Owner and Integration Readiness

**Purpose**: Resolve the approval and external-service prerequisites in
[clarify.md](./clarify.md). This phase blocks implementation of external
writes.

- [x] T001 Record owner approval or revisions for the proposed product
  decisions in `spec/clarify.md` and `spec/specification.md`.
  - **Acceptance**: The owner has explicitly approved or revised the MVP
    scope, users/roles, Cloud-only target, supported workflows, retention,
    performance, deployment, and security assumptions; the specification
    reflects those choices.
  - **Depends on**: None.

- [ ] T002 Verify Atlassian Cloud API behavior/scopes and provision
  non-production integrations recorded in `spec/research.md`.
  - **Acceptance**: The research records supported Jira issue fields,
    project/issue-type discovery, Confluence page creation and Markdown
    representation, remote issue linking, required OAuth scopes, refresh
    token behavior, pagination, and known write-timeout semantics. Findings
    are verified against official Cloud documentation and non-production
    sites; Jira/Confluence test sites, OAuth app registrations, and integration
    identities are available; no production credentials/data are used.
  - **Depends on**: T001.

- [ ] T003 Confirm the application boundary and select runtime/tooling in
  `spec/research.md`.
  - **Acceptance**: The owner confirms the `jira-confluence/` subtree, OIDC
    provider/group mapping and test client/callback configuration,
    Node.js/package-manager versions, dependency choices for OAuth, validation,
    migrations, tests, and Markdown handling, plus the runtime secret/key
    delivery method. Decisions include brief rationale and do not add an
    unneeded deployable service.
  - **Depends on**: T001.

- [ ] T004 Record the API contract and data model in `spec/api-contract.md`
  and `spec/data-model.md`.
  - **Acceptance**: The artifacts define Admin/Operator access, safe error
    responses, connection states, template versions, preview expiry,
    request-ID behavior, run states, uncertain-run reconciliation, 90-day
    retention, and external record references. The owner reviews them before
    implementation.
  - **Depends on**: T002, T003.

**Milestone M0 — Planning Ready**: T001–T004 are accepted; OIDC configuration,
Atlassian app registrations/scopes, and non-production test identities/sites
are available.

## Phase 1: Setup

**Purpose**: Establish the isolated TypeScript workspace and repeatable local
development environment.

- [ ] T005 Create the workspace and package scripts in
  `jira-confluence/package.json`.
  - **Acceptance**: The workspace contains the planned `apps/web`,
    `apps/api`, and `infra` structure; one documented package manager and
    lockfile are used; app code is isolated from `team-notes/`.
  - **Depends on**: T001–T004.

- [ ] T006 [P] Scaffold the React 18/Vite TypeScript application in
  `jira-confluence/apps/web/package.json` and
  `jira-confluence/apps/web/src/main.tsx`.
  - **Acceptance**: The web app starts from the workspace command, has
    type-check and test scripts, and contains no credentials or provider
    tokens.
  - **Depends on**: T005.

- [ ] T007 [P] Scaffold the Express TypeScript API in
  `jira-confluence/apps/api/package.json` and
  `jira-confluence/apps/api/src/server.ts`.
  - **Acceptance**: The API starts from the workspace command, has
    type-check and test scripts, and exposes no external write route yet.
  - **Depends on**: T005.

- [ ] T008 Add Docker Compose, persistent PostgreSQL storage, and safe
  configuration examples in `jira-confluence/infra/compose.yaml` and
  `jira-confluence/.env.example`.
  - **Acceptance**: Web, API, and PostgreSQL services start with the
  documented local command; PostgreSQL data survives restarts; health checks
  work; `.env.example` contains names/placeholders only and no secret values.
  - **Depends on**: T005–T007.

**Milestone M1 — Deployable Foundation**: T005–T008 pass their acceptance
criteria and a clean checkout can start the app and database.

## Phase 2: Foundational Services

**Purpose**: Complete cross-cutting identity, persistence, API, and testing
services before implementing user stories.

- [ ] T009 [P] Add versioned initial database migrations in
  `jira-confluence/infra/db/migrations/001_initial_schema.sql`.
  - **Acceptance**: Migrations define application users/roles, integration
  connection metadata, template/version records, automation runs, and
  external record references; applying and rolling back the migration is
  tested without losing unrelated data.
  - **Depends on**: T008.

- [ ] T010 Implement OIDC identity and server-side role mapping in
  `jira-confluence/apps/api/src/auth/oidc.ts`.
  - **Acceptance**: IdP-managed groups/allow-list map users to Admin or
  Operator; unauthenticated and unassigned users are denied; removing a user
  from the allowed group revokes app access; tests cover both roles.
  - **Depends on**: T007, T009, T003.

- [ ] T011 [P] Add request validation and a consistent safe error contract in
  `jira-confluence/apps/api/src/http/errors.ts`.
  - **Acceptance**: Invalid API input is rejected with a stable error
  category and corrective guidance; unexpected provider details and secrets
  are not returned; contract tests match `spec/api-contract.md`.
  - **Depends on**: T007, T004.

- [ ] T012 Add health checks, structured redacted logging, and correlation IDs
  in `jira-confluence/apps/api/src/observability/logger.ts` and
  `jira-confluence/apps/api/src/observability/health.ts`.
  - **Acceptance**: Each request/run has a correlation ID; health checks
  report application and database readiness; tests confirm credentials and
  page/issue bodies are redacted from logs.
  - **Depends on**: T008, T011.

- [ ] T013 Implement durable run-intent persistence and request-ID
  deduplication in `jira-confluence/apps/api/src/runs/run-service.ts`.
  - **Acceptance**: A run intent is committed before an external write; the
  same request ID returns the existing run without a second write; distinct
  confirmed request IDs remain distinct; run states persist as pending,
  running, succeeded, failed, or uncertain; database failure prevents a write.
  - **Depends on**: T009, T011.

- [ ] T014 Implement preview expiry and confirmation state in
  `jira-confluence/apps/api/src/automation/previews/preview-service.ts`.
  - **Acceptance**: A preview binds the final destination and values to one
  request ID, expires after five minutes, and becomes invalid after any input
  change; confirmation cannot be replayed as a new write.
  - **Depends on**: T010, T013.

- [ ] T015 Configure baseline CI and automated checks in
  `.github/workflows/jira-confluence-ci.yml`.
  - **Acceptance**: A clean install runs type checks, lint/format checks, and
  unit tests for both apps; the workflow is scoped to Jira/Confluence project
  paths; CI fails on any failed check; tests run without Atlassian
  credentials.
  - **Depends on**: T006–T014.

**Foundational Gate**: T009–T015 pass; OIDC, API validation,
durable run intent, preview expiry, and request-ID behavior are tested before
any external write is enabled.

## Phase 3: User Story 1 — Connect Jira and Confluence (P1)

**Goal**: Admins configure shared Atlassian Cloud integrations; Operators see
only accessible resources and never receive tokens.

- [ ] T016 [US1] Implement OAuth 2.0 3LO callback/state validation in
  `jira-confluence/apps/api/src/integrations/oauth/callback.ts`.
  - **Acceptance**: Jira and Confluence callbacks validate state and
  redirect/callback configuration; invalid, replayed, or cross-site
  callbacks are rejected; tests cover CSRF/state failures.
  - **Depends on**: T010, T011, T002.

- [ ] T017 [US1] Implement encrypted token storage, rotation, and revocation in
  `jira-confluence/apps/api/src/security/token-vault.ts`.
  - **Acceptance**: Tokens are encrypted at rest using a key supplied at
  runtime; refresh-token rotation is persisted safely; key rotation has a
  documented/tested re-encryption path; revocation deletes stored tokens;
  plaintext tokens never appear in API responses or logs.
  - **Depends on**: T009, T016, T003.

- [ ] T018 [P] [US1] Implement Jira connection validation and paginated project/
  issue-type discovery in
  `jira-confluence/apps/api/src/integrations/jira/resource-catalog.ts`.
  - **Acceptance**: Only resources visible to the integration identity are
  returned; pagination is complete; invalid, expired, revoked, and
  insufficient-access states map to safe connection states; tests use
  fixtures and a non-production site.
  - **Depends on**: T016, T017, T002.

- [ ] T019 [P] [US1] Implement Confluence connection validation and paginated space
  discovery in
  `jira-confluence/apps/api/src/integrations/confluence/resource-catalog.ts`.
  - **Acceptance**: Only spaces visible to the integration identity are
  returned; pagination is complete; connection errors are safely classified;
  tests use fixtures and a non-production site.
  - **Depends on**: T016, T017, T002.

- [ ] T020 [US1] Build the Admin connection-management UI in
  `jira-confluence/apps/web/src/features/auth/SignInPage.tsx` and
  `jira-confluence/apps/web/src/features/connections/ConnectionSettingsPage.tsx`.
  - **Acceptance**: Users can start/sign out of the OIDC session; Admins can
  connect, validate, view state, reconnect, and revoke each product;
  Operators cannot view/change credentials; the UI displays actionable
  connection states without secret values.
  - **Depends on**: T010, T018, T019.

- [ ] T021 [US1] Add connection and role acceptance tests in
  `jira-confluence/apps/api/tests/integrations/connections.test.ts` and
  `jira-confluence/apps/web/src/features/connections/ConnectionSettingsPage.test.tsx`.
  - **Acceptance**: Tests cover Admin success, Operator denial for connection
  management, OIDC sign-in/sign-out, inaccessible project/space filtering,
  expired credentials, revocation, pagination/rate-limit handling, and
  token/log redaction; all use mocks or non-production sites.
  - **Depends on**: T018–T020.

**Milestone M2 — Connected Non-Production Environment**: Admins can authorize
both products, validate access, and view filtered resources; all token and
authorization tests pass.

## Phase 4: User Story 2 — Create a Jira Issue (P1)

**Goal**: Operators create supported Jira issues from forms or published
templates, with a final preview and safe write handling.

- [ ] T022 [US2] Implement shared template/version APIs in
  `jira-confluence/apps/api/src/templates/routes.ts`.
  - **Acceptance**: Admins can create, update, publish, and retire shared
  templates; updates create immutable versions; Operators can read published
  versions only; missing required values are rejected; scripts/expressions
  are not evaluated.
  - **Depends on**: T009–T011, T021.

- [ ] T023 [US2] Build the Admin template-management UI in
  `jira-confluence/apps/web/src/features/templates/TemplateAdminPage.tsx`.
  - **Acceptance**: Admins can edit and publish a new version, retire a
  template, and view version history; Operators cannot administer templates
  and can select only published versions.
  - **Depends on**: T022.

- [ ] T024 [US2] Implement Jira create-field discovery and supported-field
  validation in `jira-confluence/apps/api/src/integrations/jira/fields.ts`.
  - **Acceptance**: Project and issue-type metadata identifies supported and
  required fields; the app supports summary, description, priority, assignee,
  and labels; unsupported required fields block create with a safe explanation.
  - **Depends on**: T018, T021.

- [ ] T025 [US2] Build the Jira issue form in
  `jira-confluence/apps/web/src/features/issues/JiraIssueForm.tsx`.
  - **Acceptance**: Operators select an accessible project and issue type,
  enter required/optional supported fields, and choose a published template;
  client validation agrees with the API validation contract.
  - **Depends on**: T020, T023, T024.

- [ ] T026 [US2] Implement Jira issue preview and confirmation UI in
  `jira-confluence/apps/web/src/features/issues/JiraIssuePreview.tsx`.
  - **Acceptance**: Preview shows destination, selected template/version,
  and final values; it expires after five minutes; edits invalidate it; the
  UI prevents duplicate confirmation while a request is pending.
  - **Depends on**: T014, T025.

- [ ] T027 [US2] Implement confirmed Jira issue creation in
  `jira-confluence/apps/api/src/integrations/jira/issues.ts`.
  - **Acceptance**: The API rechecks authorization/metadata, persists run
  intent before calling Jira, submits only after confirmation, and returns
  the issue key/URL when available; ambiguous timeout is recorded as
  uncertain and is never automatically retried.
  - **Depends on**: T013, T014, T018, T021, T024.

- [ ] T028 [US2] Add Jira issue-creation acceptance and failure tests in
  `jira-confluence/apps/api/tests/integrations/jira/issue-creation.test.ts`
  and `jira-confluence/apps/web/src/features/issues/JiraIssueForm.test.tsx`.
  - **Acceptance**: Tests cover a successful create, required/unsupported
  fields, expired preview, permission change, same-request replay, known
  rejection, 429/5xx and `Retry-After` behavior, database outage, and
  ambiguous write timeout. Tests use mocks or a non-production Jira site.
  - **Depends on**: T025–T027.

**Milestone M3 — Jira Issue MVP**: One supported issue can be created through
the confirmed flow; duplicate request IDs do not cause repeated writes; all
specified rejection and uncertainty cases pass.

## Phase 5: User Story 3 — Create a Confluence Page (P1)

**Goal**: Operators create safe, root-level Confluence Cloud pages from
Markdown or published templates.

- [ ] T029 [US3] Implement the supported Markdown parser, sanitizer, and
  Confluence-format converter in
  `jira-confluence/apps/api/src/content/markdown.ts`.
  - **Acceptance**: Headings, paragraphs, emphasis, links, ordered/unordered
  lists, blockquotes, inline code, and fenced code blocks render consistently;
  raw HTML, macros, and attachments are rejected; XSS payload tests confirm
  unsafe markup is not emitted.
  - **Depends on**: T003, T011, T021.

- [ ] T030 [US3] Implement Confluence page preparation and creation in
  `jira-confluence/apps/api/src/integrations/confluence/pages.ts`.
  - **Acceptance**: API accepts a title, root-space target, supported Markdown
  and a published template version; it rechecks access, persists run intent,
  requires confirmation, and returns the page identifier/URL when available.
  - **Depends on**: T013, T014, T019, T021, T022, T029.

- [ ] T031 [US3] Build the Confluence page editor, template selection, preview, and
  confirmation flow in
  `jira-confluence/apps/web/src/features/pages/ConfluencePageEditor.tsx`.
  - **Acceptance**: The UI shows the sanitized rendered page and destination;
  unsupported content or missing placeholders block submission; edits and
  expired previews require a new preview; confirmation cannot be duplicated.
  - **Depends on**: T020, T023, T029, T030.

- [ ] T032 [US3] Add Confluence page acceptance and content-safety tests in
  `jira-confluence/apps/api/tests/integrations/confluence/page-creation.test.ts`
  and `jira-confluence/apps/web/src/features/pages/ConfluencePageEditor.test.tsx`.
  - **Acceptance**: Tests cover successful creation, supported Markdown,
  raw HTML/macros/attachments rejection, missing template fields, revoked
  access, expired preview, duplicate request replay, and uncertain write
  outcomes using mocks or a non-production Confluence site.
  - **Depends on**: T029–T031.

**Milestone M4 — Confluence Page MVP**: A supported page can be previewed and
created in an accessible space; unsafe/unsupported content never reaches the
external write.

## Phase 6: User Story 4 — Link a Jira Issue and Confluence Page (P2)

**Goal**: Add a one-way Jira remote link to an existing Confluence page.

- [ ] T033 [US4] Build issue/page selection and remote-link preview in
  `jira-confluence/apps/web/src/features/links/JiraConfluenceLinkForm.tsx`.
  - **Acceptance**: Operators can select only accessible Jira issues and
  Confluence pages; preview identifies both records and the exact Jira link
  destination; the confirmation expires after five minutes.
  - **Depends on**: T018, T019, T020, T021, T014.

- [ ] T034 [US4] Implement Jira remote-link creation in
  `jira-confluence/apps/api/src/integrations/jira/remote-links.ts`.
  - **Acceptance**: A confirmed request adds a Jira remote link to the page
  URL; it does not edit Confluence or unlink records; request-ID replay is
  deduplicated; ambiguous response loss becomes uncertain.
  - **Depends on**: T013, T014, T018, T019, T021.

- [ ] T035 [US4] Add remote-link acceptance tests in
  `jira-confluence/apps/api/tests/integrations/jira/remote-links.test.ts`
  and `jira-confluence/apps/web/src/features/links/JiraConfluenceLinkForm.test.tsx`.
  - **Acceptance**: Tests cover accessible/inaccessible record selection,
  preview/confirmation, a successful link visible on the Jira issue and in
  run history, permission denial, duplicate request ID, known rejection,
  uncertain timeout, and the absence of a Confluence-side write.
  - **Depends on**: T033, T034.

**Milestone M5 — Linking MVP**: A confirmed link is visible from the Jira
issue and in the run result; the application does not promise a reciprocal
Confluence edit.

## Phase 7: User Story 5 — Review Automation Results (P2)

**Goal**: Provide role-filtered run history, 90-day retention, and
reconciliation for uncertain writes.

- [ ] T036 [US5] Implement role-filtered run history API in
  `jira-confluence/apps/api/src/runs/history.ts`.
  - **Acceptance**: Operators can list/read only their runs; Admins can list
  all runs; results contain action, status, safe summary, timestamps,
  correlation ID, and returned record references but no request/response
  bodies or secrets.
  - **Depends on**: T013, T027, T030, T034.

- [ ] T037 [US5] Build run-history list and detail views in
  `jira-confluence/apps/web/src/features/runs/RunHistoryPage.tsx`.
  - **Acceptance**: The UI shows each run's state, safe error/corrective step,
  retry safety, correlation ID, and external links; access matches the
  Operator/Admin policy.
  - **Depends on**: T036.

- [ ] T038 [US5] Implement uncertain-run reconciliation in
  `jira-confluence/apps/api/src/runs/reconciliation.ts` and
  `jira-confluence/apps/web/src/features/runs/RunReconciliation.tsx`.
  - **Acceptance**: Operators can attach a verified external record reference
  or close a run as unresolved with a duplicate-risk warning; neither action
  reports an unresolved write as successful; reconciliation is audited in
  run metadata without storing provider payloads.
  - **Depends on**: T036, T037.

- [ ] T039 [US5] Implement 90-day retention and deactivated-user de-identification
  in `jira-confluence/apps/api/src/runs/retention.ts`.
  - **Acceptance**: Runs older than 90 days are deleted; deactivated users
  are represented by a non-PII identifier until expiry; tests verify
  boundary dates and that other users' history is unchanged.
  - **Depends on**: T009, T036.

- [ ] T040 [US5] Implement stale-run recovery in
  `jira-confluence/apps/api/src/runs/recovery.ts`.
  - **Acceptance**: A run left running for more than two minutes is marked
  uncertain after restart/recovery; no remote write is repeated; recovery
  behavior is tested with database and provider failures.
  - **Depends on**: T013, T027, T030, T034.

- [ ] T041 [US5] Add run-history and recovery acceptance tests in
  `jira-confluence/apps/api/tests/runs/run-lifecycle.test.ts` and
  `jira-confluence/apps/web/src/features/runs/RunHistoryPage.test.tsx`.
  - **Acceptance**: Tests cover role visibility, safe content, all run states,
  reconciliation, retention, de-identification, and restart recovery.
  - **Depends on**: T036–T040.

**Milestone M6 — Operationally Trustworthy Runs**: Operators and Admins see
the right history, uncertain writes can be reconciled safely, and retention
and recovery tests pass.

## Phase 8: Polish and Release

**Purpose**: Verify the integrated MVP against the plan, specification, and
constitution.

- [ ] T042 Add end-to-end acceptance coverage in
  `jira-confluence/tests/e2e/mvp-automation.spec.ts`.
  - **Acceptance**: A non-production scenario covers OIDC sign-in, connection
  setup, issue creation, page creation, linking, and run review; negative
  permission and uncertain-write scenarios are included; production accounts
  are never used.
  - **Depends on**: T021, T028, T032, T035, T041.

- [ ] T043 Complete security and secret-handling verification in
  `jira-confluence/tests/security/mvp-security.test.ts`.
  - **Acceptance**: Tests verify role enforcement, token encryption/key
  handling, callback state validation, safe Markdown rendering, log/API
  redaction, request-ID replay behavior, and no external write before
  confirmation.
  - **Depends on**: T042.

- [ ] T044 Verify capacity and response-time targets in
  `jira-confluence/tests/performance/mvp-capacity.test.ts`.
  - **Acceptance**: Repeatable tests exercise 10 users, 100 runs/day, five
  concurrent runs, and app-only p95 latency below two seconds; Atlassian wait
  time is excluded and results are recorded.
  - **Depends on**: T042.

- [ ] T045 Verify accessibility and supported browsers in
  `jira-confluence/tests/accessibility/critical-flows.test.ts`.
  - **Acceptance**: Critical flows are keyboard-operable and meet the WCAG
  2.1 AA target in the latest stable Chrome, Edge, Firefox, and Safari on
  desktop and mobile; findings are resolved or documented before release.
  - **Depends on**: T042.

- [ ] T046 Verify backup, restore, and key rotation procedures in
  `jira-confluence/infra/runbooks/backup-restore.md` and
  `jira-confluence/infra/runbooks/key-rotation.md`.
  - **Acceptance**: A database restore exercise meets the proposed 24-hour
  RPO and four-hour RTO; key rotation re-encrypts stored tokens without
  exposing them; revoked connections have no usable stored tokens.
  - **Depends on**: T017, T039, T042.

- [ ] T047 Document single-host deployment and runtime operations in
  `jira-confluence/README.md`.
  - **Acceptance**: Instructions cover Compose startup, required configuration,
  reverse-proxy TLS assumptions, migrations, health checks, backup/restore,
  connection reauthorization, and support using run correlation IDs; no
  secret values are included.
  - **Depends on**: T008, T046.

- [ ] T048 Complete release traceability and owner acceptance in
  `spec/specification.md`, `spec/plan.md`, and `spec/tasks.md`.
  - **Acceptance**: Each functional/quality requirement maps to one or more
  passing tests or an explicitly approved exception; all user stories pass
  acceptance; the owner approves or revises remaining proposed assumptions;
  the M7 release gate is recorded.
  - **Depends on**: T042–T047.

**Milestone M7 — MVP Release Candidate**: T042–T048 pass; acceptance,
security, performance, accessibility, backup/recovery, and deployment gates
are complete.

## Dependencies and Execution Order

- **Phase 0** (T001–T004) is the approval and research gate. Do not begin
  external writes before M0.
- **Setup** (T005–T008) precedes all application work.
- **Foundational** (T009–T015) blocks every user story.
- **US1** (T016–T021) enables shared Cloud connections and resource discovery.
- **US2** (T022–T028) and **US3** (T029–T032) are P1 workflows after US1.
  US3 depends on shared template tasks T022–T023 and foundational safe-write
  tasks T013–T014, but not on Jira-specific issue tasks T024–T028; the two
  workflows can proceed in parallel after those shared dependencies.
- **US4** (T033–T035) is P2 and depends on resource discovery plus the
  confirmed-write framework; it can link records not created by this app.
- **US5** (T036–T041) depends on the durable run ledger and write workflows.
- **Polish** (T042–T048) gates release and depends on all accepted stories.

## Implementation Strategy

1. Complete M0 and freeze the approved requirements before choosing libraries
   or enabling any Atlassian write.
2. Deliver M1 and the Foundational phase; verify OIDC, migrations, preview
   expiry, request IDs, and durable run intent independently.
3. Implement and acceptance-test US1, then implement the P1 Jira and
   Confluence create flows as independently testable slices, sharing only the
   template and safe-write components they require.
4. Add P2 linking and run-history/reconciliation after the safe-write
   framework is proven.
5. Complete all release tasks; do not mark a task complete without its stated
   acceptance evidence.

## Notes

- `[P]` marks work that can proceed in parallel without overlapping files or
  depending on an incomplete task.
- `[US1]`–`[US5]` map to user stories in
  [specification.md](./specification.md).
- All new application code is planned under `jira-confluence/`; preserve the
  unrelated `team-notes/` project.
- No effort estimates or calendar dates are assigned; they depend on Phase 0
  decisions and availability of Atlassian/OIDC test environments.
