# Feature Specification: Jira/Confluence Automation MVP

**Feature Branch**: `[001-jira-confluence-mvp]` *(proposed identifier)*

**Created**: 2026-12-14

**Status**: Draft — proposed defaults pending owner confirmation

**Input**: User description: "Create a detailed SpecKit specification for my Jira/Confluence automation project. Tech stack: React 18 + Vite frontend, Node.js + Express backend, PostgreSQL 15 database via Docker."

## Scope

This draft defines a single-organization web application for authenticated
operators to create Jira issues, create Confluence pages, and link an issue to
a page. These product choices are proposed defaults based only on the project
name and supplied technology stack; they are not confirmed stakeholder
requirements. See [clarify.md](./clarify.md) for the complete decision record.
Before implementation, each independently deployable workflow will receive a
focused Spec Kit feature specification.

### In Scope for the Assumed MVP

- Authenticate application users through the organization's existing OIDC
  identity provider, with Admin and Operator roles.
- Maintain one shared Jira Cloud connection and one shared Confluence Cloud
  connection for one organization.
- Create Jira issues and Confluence pages using guided forms or published,
  versioned templates.
- Preview and explicitly confirm each external write.
- Add a Jira remote link from an accessible Jira issue to an accessible
  Confluence page.
- Show run outcomes and retain sanitized run history for 90 days.

### Out of Scope for the Assumed MVP

- Jira/Confluence Data Center, multiple sites, and multiple organizations.
- Unattended or schedule-triggered automation.
- General-purpose workflow authoring, arbitrary scripting, or a rules engine.
- Continuous, bidirectional synchronization between Jira and Confluence.
- Bulk changes, updates to existing Jira issues or Confluence pages, comments,
  attachments, and issue status transitions.
- Reciprocal Confluence-page edits when adding a Jira link, and unlinking.
- AI-generated or automatically inferred issue/page content.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Connect Jira and Confluence (Priority: P1)

As an Admin, I want to configure shared Jira Cloud and Confluence Cloud
connections so that authorized Operators can run workflows using the
organization's approved integration identities.

**Why this priority**: A working, appropriately permissioned connection is a
prerequisite for every integration workflow.

**Independent Test**: Using a non-production Atlassian site, an Admin can
authorize each connection, validate authentication and accessible resources,
and verify that Operators cannot view or change connection secrets.

**Acceptance Scenarios**:

1. **Given** an Admin authenticated through the organization's OIDC provider,
   **When** the Admin authorizes a Jira or Confluence Cloud connection,
   **Then** the application validates authentication and lists only resources
   accessible to that integration identity.
2. **Given** an expired, revoked, or insufficient connection, **When** an
   Admin validates it, **Then** the application shows the connection state and
   a safe next step without exposing a token.
3. **Given** a saved shared connection, **When** an Operator views settings,
   **Then** the Operator cannot retrieve or change credentials.
4. **Given** a user not assigned the Admin or Operator role, **When** they
   access the application, **Then** the request is denied.
5. **Given** an Operator is removed from the IdP-managed group, **When** they
   next access the application, **Then** their application access is denied
   and their existing run records remain subject to the 90-day retention
   policy.

### User Story 2 - Create a Jira issue (Priority: P1)

As an Operator, I want to create a Jira issue from a guided form or published
template so that routine issue creation is consistent and repeatable.

**Why this priority**: Issue creation is an assumed core Jira automation
workflow and provides standalone value.

**Independent Test**: With a connected non-production Jira Cloud site, an
Operator can prepare, preview, confirm, and verify one supported issue.

**Acceptance Scenarios**:

1. **Given** an accessible project and issue type, **When** the Operator
   supplies a summary and optional supported fields, **Then** the application
   validates them and previews the destination and final values.
2. **Given** a valid preview, **When** the Operator confirms within five
   minutes, **Then** the application rechecks access, creates the issue once
   for that request ID, and displays its key and URL when returned.
3. **Given** the selected project requires a field the application does not
   support, **When** the Operator previews the issue, **Then** submission is
   blocked and the unsupported requirement is explained.
4. **Given** an expired preview or changed project metadata, **When** the
   Operator submits, **Then** the application requires an updated preview.
5. **Given** Jira rejects the request, **When** submission completes, **Then**
   the application reports the failure and does not present the issue as
   successfully created.

### User Story 3 - Create a Confluence page (Priority: P1)

As an Operator, I want to create a Confluence page in a selected space from
Markdown or a published template so that project documentation follows a
consistent structure.

**Why this priority**: Page creation is the assumed core Confluence workflow
and can be tested independently of Jira issue creation.

**Independent Test**: With a connected non-production Confluence Cloud site,
an Operator can prepare, preview, confirm, and verify one page.

**Acceptance Scenarios**:

1. **Given** an accessible space, **When** the Operator enters a title and
   Markdown body or chooses a published template, **Then** the application
   shows a sanitized preview with the destination space.
2. **Given** a valid preview, **When** the Operator confirms within five
   minutes, **Then** the application rechecks access, creates the page, and
   displays its URL when returned.
3. **Given** missing required template values or unsupported Markdown,
   **When** the Operator previews the page, **Then** the application identifies
   the problem and does not submit the page.
4. **Given** the selected space is inaccessible or the connection is revoked,
   **When** the Operator submits, **Then** the application reports failure
   without claiming that the page was created.

### User Story 4 - Link a Jira issue and Confluence page (Priority: P2)

As an Operator, I want to add a Jira link to a Confluence page from a Jira
issue so that the documentation can be opened from the issue.

**Why this priority**: Linking joins the two services and completes the
assumed cross-product workflow, but each create workflow is independently
useful.

**Independent Test**: Given an accessible Jira issue and Confluence page, an
Operator can preview and confirm a remote link and verify that it appears on
the Jira issue and in the application run result.

**Acceptance Scenarios**:

1. **Given** an accessible Jira issue and Confluence page, **When** the
   Operator previews a link, **Then** the application identifies the Jira
   issue, page URL, and intended Jira remote link.
2. **Given** a valid preview, **When** the Operator confirms within five
   minutes, **Then** the application rechecks access and creates the remote
   link on the Jira issue.
3. **Given** Jira may have accepted the link but the response is lost,
   **When** the run completes, **Then** the application marks it uncertain
   and does not automatically submit the link again.

### User Story 5 - Review automation results (Priority: P2)

As an Operator, I want to review the status and outcome of my
automation runs so that I can tell what changed and safely decide what to do
next.

**Why this priority**: Clear outcomes are necessary to operate integrations
reliably, especially when an external service is unavailable or a write
outcome cannot be verified.

**Independent Test**: Run successful, failed, and uncertain operations against
controlled test services and verify their status, summary, and safe error
details in the run history.

**Acceptance Scenarios**:

1. **Given** a completed run, **When** its initiating Operator opens the
   result, **Then** the application shows the action, status, safe summary,
   correlation ID, and returned record references.
2. **Given** an Admin opens run history, **When** the history is displayed,
   **Then** it includes runs from all users; an Operator can see only their own
   runs.
3. **Given** a failed or uncertain run, **When** the user reviews the result,
   **Then** the application distinguishes known failures from unverified
   external effects and explains the safe next action.
4. **Given** a run is older than 90 days, **When** retention cleanup runs,
   **Then** the run record is deleted.
5. **Given** an error contains credentials or external content, **When** the
   result is stored or shown, **Then** secrets and content bodies are omitted
   or redacted.
6. **Given** a run is uncertain, **When** the Operator verifies the outcome
   in Atlassian, **Then** they can attach the discovered record reference or
   close the run as unresolved without marking it successful.

### Edge Cases

- A connection expires or loses required permissions between validation and
  submission.
- The target project or space is deleted, renamed, or becomes inaccessible.
- An external service times out after accepting a write, leaving the outcome
  uncertain; retrying must not silently create a duplicate.
- Jira or Confluence rate-limits a request or is temporarily unavailable.
- A confirmed write is submitted again with the same request ID, or two
  operators separately confirm equivalent operations concurrently.
- A write succeeds remotely but the application cannot persist or receive the
  result; the run must be reconciled as uncertain.
- The external service returns incomplete, unexpected, or oversized data.
- A template contains missing, malformed, or unsupported placeholders.
- Markdown contains raw HTML, macros, or attachments, which are not supported.
- The application database is unavailable while a run is being recorded.
- A user attempts to access another user's connection or run without
  authorization.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST authenticate users through the organization's
  OpenID Connect identity provider, map IdP-managed groups or an allow-list to
  Admin and Operator roles, and deny access to users outside those groups.
- **FR-002**: System MUST allow Admins to configure, validate, and revoke one
  shared Jira Cloud integration identity and one shared Confluence Cloud
  integration identity using Atlassian OAuth 2.0 3LO. If authorization is
  revoked, the connection MUST be marked unavailable until reauthorized by
  an active Admin.
- **FR-003**: System MUST list only projects, issue types, and spaces
  accessible to the configured Atlassian integration identities.
- **FR-004**: System MUST allow an Operator to prepare a Jira issue with a
  project, issue type, summary, and optional description, priority, assignee,
  and labels when supported by the project.
- **FR-005**: System MUST discover required Jira fields and block submission
  when the selected project requires a field the application does not
  support.
- **FR-006**: System MUST allow an Operator to prepare a Confluence page with
  a title and Markdown body in the root of a selected space. Supported
  Markdown includes headings, paragraphs, emphasis, links, ordered/unordered
  lists, blockquotes, inline code, and fenced code blocks; raw HTML, macros,
  and attachments are unsupported.
- **FR-007**: System MUST allow Admins to create, update, publish, and retire
  shared, versioned templates and Operators to use published versions.
- **FR-008**: System MUST support named, operator-filled template fields and
  MUST reject missing required values; it MUST NOT execute template scripts
  or expressions.
- **FR-009**: System MUST show a preview of the destination and final values
  (including selected template/version and content) for every external write
  and require explicit confirmation within five minutes. Editing any input
  invalidates the preview and requires a new one.
- **FR-010**: System MUST revalidate application authorization, Atlassian
  access, and relevant target metadata before performing a confirmed write.
- **FR-011**: System MUST create a Jira issue or Confluence page only after
  confirmation and show the external record identifier and URL when returned.
- **FR-012**: System MUST allow an Operator to link an accessible Confluence
  page to an accessible Jira issue by adding a Jira remote link; it MUST NOT
  edit the Confluence page to add a reciprocal link.
- **FR-013**: System MUST report each run as pending, running, succeeded,
  failed, or uncertain. For non-success states, it MUST show a safe error
  category, corrective step, correlation ID, and whether retry is safe.
- **FR-014**: System MUST retain run metadata for 90 days and delete it after
  expiry; Operators can view their own runs and Admins can view all runs.
  When a user is deactivated, replace their display identity with a non-PII
  deactivated-user identifier.
- **FR-015**: System MUST keep template versions immutable for runs that have
  already been previewed or submitted.
- **FR-016**: System MUST deduplicate a repeated submission carrying the same
  application-generated request ID and return the associated run rather than
  creating a second operation. The UI MUST disable repeat submission while
  that request is pending.
- **FR-017**: System MUST provide access controls so users cannot retrieve
  connections, templates, or run history outside their assigned role and
  ownership.
- **FR-018**: System MUST let an Operator reconcile an uncertain run by
  attaching a verified external record reference or closing the run as
  unresolved with a duplicate-risk warning; closing it MUST NOT report
  success.

### Quality Requirements

- **NFR-001 — Credential security**: System MUST store OAuth tokens encrypted
  at rest using an application-controlled key supplied outside source control
  (for example, as a Docker secret), support the provider's refresh-token
  rotation and application-key rotation with documented re-encryption, and
  never expose credentials to the browser, logs, API responses, or run
  history. Revoking a connection MUST revoke and delete its stored tokens.
- **NFR-002 — Least privilege and access checks**: System MUST use supported
  Atlassian APIs and minimum required permissions. It MUST check application
  authorization at preview and submission, refresh available target metadata
  at preview, and enforce Atlassian write permission through the external
  operation at submission.
- **NFR-003 — External-service reliability**: System MUST paginate where
  required and handle authentication, permission, validation, timeout, and
  rate-limit responses explicitly. External requests MUST time out after 30
  seconds. Read-only requests MAY be retried at most twice for transient
  network errors, HTTP 429, and HTTP 5xx responses, honoring `Retry-After`.
- **NFR-004 — Safe retries**: System MAY retry a write only when an external
  response proves that no side effect occurred. It MUST NOT automatically
  retry an ambiguous write; it MUST mark the operation uncertain and require
  reconciliation before another write.
- **NFR-005 — Content safety and privacy**: System MUST sanitize or safely
  encode user and external content before rendering. Run history and logs MUST
  exclude credentials and full issue/page request or response bodies.
- **NFR-006 — Persistence and recovery**: System MUST persist run intent
  before an external write and MUST NOT start writes while PostgreSQL is
  unavailable. Runs with an unrecorded result MUST be reconciled as uncertain.
  A run MUST finish within two minutes; a pre-write timeout fails without
  writing, while a write timeout is uncertain. After recovery, any run left
  running beyond its lease MUST be marked uncertain for reconciliation.
- **NFR-007 — Performance and capacity**: System MUST support one organization,
  up to 10 users, one site per Atlassian product, 100 runs per day, and five
  concurrent runs. App-only requests MUST meet a p95 response time below two
  seconds, excluding external-service latency.
- **NFR-008 — Deployment and durability**: System MUST run the frontend,
  backend, and PostgreSQL 15 using Docker Compose for the initial single-host
  deployment. PostgreSQL data MUST persist across restarts. Provide daily
  backups and documented restore steps targeting an RPO of 24 hours and RTO
  of four hours. Use versioned, explicit database migrations and document
  runtime configuration. TLS termination is provided by the host's reverse
  proxy; the organization operates the host and the MVP has no uptime SLA.
- **NFR-009 — Accessibility**: The responsive web interface MUST target WCAG
  2.1 AA and support the latest stable Chrome, Edge, Firefox, and Safari
  releases on desktop and mobile at release time.
- **NFR-010 — Testability**: All core behavior MUST be testable with
  deterministic mocks and repeatable fixtures. Provider API contracts MUST
  be tested against fixtures; release smoke tests MUST use dedicated
  non-production Jira and Confluence Cloud sites, never production data.
- **NFR-011 — Observability**: System MUST provide health checks and structured
  logs with run correlation IDs, while redacting credentials and sensitive
  content. Operators report support issues to an Admin using the correlation
  ID; automatic alerting is out of scope for v1.

### Key Entities

- **Application User**: An OIDC-authenticated person assigned the Admin or
  Operator role.
- **Integration Connection**: An Admin-managed shared connection to one
  Atlassian Cloud product, with non-secret site metadata, validation state,
  and a protected token reference.
- **Automation Template**: A shared, versioned set of supported fields and
  operator-filled placeholders for creating an issue or page.
- **Automation Run**: One confirmed operation with a unique request ID,
  initiating user, timestamps, action, state, target identifiers, and safe
  diagnostic summary.
- **External Record Reference**: A Jira issue or Confluence page reference
  containing product, stable ID, display key/title, and URL.
- **Run Step**: A single external operation within a run, with its outcome
  and any external record reference.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Acceptance tests verify OIDC sign-in, Admin/Operator
  authorization, connection validation, issue creation, page creation, and
  Jira remote linking against mocks and non-production Cloud sites.
- **SC-002**: Replaying a submission with the same request ID returns the
  original run and does not issue a second external write; a newly confirmed
  run is treated as a distinct operation.
- **SC-003**: Tests verify that no external write occurs before confirmation,
  and that expired previews or changed permissions require a new preview.
- **SC-004**: For every tested success, rejection, timeout, rate limit, and
  uncertain write, the displayed state matches the verified outcome and
  provides a safe next action.
- **SC-005**: Security tests verify role-based access and confirm that
  credentials and page/issue content bodies do not appear in client responses,
  run history, or application logs.
- **SC-006**: Load tests verify the assumed capacity of 10 users, 100 runs per
  day, and five concurrent runs, with app-only requests below two seconds at
  p95.
- **SC-007**: Retention tests verify run records are removed after 90 days;
  recovery exercises verify daily backup restoration against the proposed
  24-hour RPO and four-hour RTO.
- **SC-008**: Accessibility checks verify keyboard operation and WCAG 2.1 AA
  conformance for critical workflows on supported browsers.

## Assumptions

- **A-001**: The MVP is an operator-driven web application; it does not
  automatically infer content, run on a schedule, or synchronize records.
- **A-002**: The MVP supports one organization, one Jira Cloud site, and one
  Confluence Cloud site; Data Center and multiple sites are excluded.
- **A-003**: The MVP includes independent Jira issue creation, Confluence page
  creation, and one-way Jira remote linking to a Confluence page.
- **A-004**: Application identity uses the organization's existing OIDC
  provider. Admins manage connections and templates; Operators run workflows
  and see their own run history.
- **A-005**: Jira and Confluence connections use Admin-managed OAuth
  integration identities with minimum permissions. Tokens are encrypted in
  PostgreSQL and the encryption key is supplied outside source control.
- **A-006**: Jira issue fields are limited to project, issue type, summary,
  description, priority, assignee, and labels. Unsupported required fields
  block creation.
- **A-007**: Confluence pages use sanitized Markdown in a selected space's
  root. Templates are shared, Admin-managed, versioned, and limited to
  operator-filled placeholders.
- **A-008**: Every external write is previewed, explicitly confirmed, and
  revalidated within five minutes. Repeated request IDs are deduplicated;
  ambiguous write outcomes are not retried automatically.
- **A-009**: Run records contain metadata and sanitized errors only, are
  visible to the initiating Operator and Admins, and expire after 90 days.
- **A-010**: The initial target is 10 users, 100 runs per day, five concurrent
  runs, and app-only p95 latency below two seconds.
- **A-011**: Docker Compose runs the React/Vite frontend, Express backend, and
  PostgreSQL 15 for a single-host deployment. Daily backups target a 24-hour
  RPO and four-hour RTO.
- **A-012**: Frontend and backend code use TypeScript; the UI targets WCAG 2.1
  AA and current desktop and mobile browsers.
- **A-013**: Automated tests use deterministic mocks and dedicated
  non-production Atlassian Cloud sites maintained by project Admins;
  production credentials/data are never used in automated tests.
- **A-014**: All product decisions above are proposed defaults derived from
  the project name and supplied stack, not user-confirmed requirements. The
  owner should approve or revise them before implementation.
