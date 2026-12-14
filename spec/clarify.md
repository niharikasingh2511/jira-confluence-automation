# Specification Review: Jira/Confluence Automation

- **Reviewed**: 2026-12-14
- **Documents**: [specification.md](./specification.md),
  [constitution.md](./constitution.md)

## Owner Approval

**Approved**: 2026-12-14

The project owner approved the proposed MVP baseline by instructing the
implementation to proceed. The approval covers the MVP scope, user roles,
Jira/Confluence Cloud-only target, supported workflows, 90-day retention,
performance and deployment targets, and the security assumptions recorded in
the proposed answers below.

The branch identifier remains `[001-jira-confluence-mvp]` for planning.
This approval does not replace the required M0 integration research or M0
contract/data-model artifacts.

**Review outcome**: The documents agree on the frontend, backend, and database
stack. The proposed answers below are recorded as the approved MVP baseline.

The original review questions are grouped by implementation impact. The
proposed answers at the end of this file resolve them for a draft plan.

## P0 — Decisions Needed Before Planning (Proposed Answers Below)

### C-01. Confirm the product's actual MVP workflows

**References**: Scope; Assumptions A-001 and A-003; User Stories 2–4.

The specification assumes manual Jira issue creation, Confluence page
creation, and issue/page linking. Those workflows were inferred; the original
input supplied only the project name and technology stack.

**Questions**

- Are all three workflows required for the first release?
- What repetitive task should each workflow automate, and what steps or data
  should the automation fill in or derive?
- Are there other required Jira or Confluence actions, such as updating
  existing records, comments, attachments, or status transitions?
- Which workflow is the primary MVP and should be prioritized first?

### C-02. Specify Atlassian deployment targets

**References**: Out of Scope; Assumption A-002; Needs Clarification Before
Planning.

The planning draft assumes Jira Cloud and Confluence Cloud while deferring
Data Center; the owner approved this Cloud-only target in the MVP baseline.

**Questions**

- Is the target Jira Cloud, Confluence Cloud, Data Center, or a combination?
- If Data Center is required, which versions and supported API capabilities
  must be covered?
- Is the app connecting to one fixed Atlassian site or to sites selected by
  each customer/operator?

### C-03. Define application identity, authorization, and tenancy

**References**: User Stories 1–5; FR-001, FR-012; Key Entities: Operator and
Integration Connection.

"Authorized operator" and "access controls" are not defined. There is no
requirement for application sign-in, user provisioning, roles, or tenant
boundaries, even though connections and run history are associated with
operators.

**Questions**

- How do users authenticate to this application?
- Is the app single-user, a shared internal tool, or a multi-user/multi-tenant
  product?
- Which roles exist, and which actions can each role perform?
- Are connections, templates, and run history private to their owner, shared
  within a team, or shared across an organization?
- How are users invited, disabled, or removed, and what happens to their
  connections and run history afterward?

### C-04. Define connection ownership and authentication

**References**: Constitution — Secure Integration by Default; User Story 1;
FR-001–FR-002; Assumptions A-004–A-005.

The constitution allows environment-based configuration or an approved secret
store. The feature specification describes operator-configured connections and
protected credential references, but does not choose between application-wide
service credentials and credentials owned by individual operators. These
models have different permission, storage, and access-control implications.

**Questions**

- Which Atlassian authentication method is approved for each target
  deployment?
- Are credentials personal user credentials, shared service-account
  credentials, or both?
- Where are credentials stored, encrypted, rotated, revoked, and deleted?
- What minimum scopes/permissions are required for each supported workflow?
- Does connection validation only check authentication, or also verify
  project/space access and each required operation?
- What connection states must users be able to see and act on (for example,
  expired, revoked, or insufficient permissions)?

## P1 — Decisions Needed Before Implementing Affected Workflows (Proposed Answers Below)

### C-05. Define Jira issue creation

**References**: User Story 2; FR-003–FR-005.

The issue fields and validation behavior are unspecified. Jira projects can
have different issue types, required fields, workflows, and custom fields.

**Questions**

- Which project and issue types are supported?
- Which fields must be set, and which are optional (for example summary,
  description, priority, assignee, labels, parent, or custom fields)?
- Must the form discover required fields dynamically from Jira, or use
  project-specific configuration?
- Are attachments, comments, issue transitions, or linking to other Jira
  issues part of creation?
- What happens if a required Jira field is unsupported by the application?

### C-06. Define Confluence page creation and templates

**References**: In Scope; User Story 3; FR-006–FR-008; Key Entities:
Automation Template; Edge Cases.

The specification mentions templates and unsupported page content, but does
not define page format, template lifecycle, or template behavior. No
functional requirement describes creating, editing, sharing, or selecting
templates.

**Questions**

- What content format is accepted and rendered (plain text, Markdown,
  Confluence storage format, or another format)?
- Should pages support parent pages, labels, restrictions, attachments, or
  page properties?
- Who can create, edit, publish, and use templates?
- Are templates global, organization-wide, or user-owned?
- Which placeholders or dynamic values are supported, and how are missing or
  invalid values handled?
- Should templates be versioned, and can a run use a template that changed
  after the preview?

### C-07. Define what “link Jira and Confluence” means

**References**: Scope; User Story 4; FR-009.

The draft says the relationship should be visible “from either record,” while
the acceptance scenario permits it to be visible in one or both external
destinations. It does not specify whether this is an external Jira/Confluence
relationship, a link stored only by this application, or both.

**Questions**

- What exact external operation creates the relationship?
- Must the relationship be visible from Jira, Confluence, or both?
- Does linking add a Jira issue link, a Confluence page link, a remote link,
  or another supported relationship?
- Is linking available only for records created together by this app, or also
  for any existing records the operator can access?
- Can a link be removed or changed, and would that require confirmation?
- What is the expected result if one system accepts the link and the other
  rejects it?

### C-08. Define preview and confirmation behavior

**References**: Constitution — Safe, Explicit Automation; User Stories 2–4;
FR-004–FR-009.

Issue creation, page creation, and linking all require confirmation, although
the constitution specifically requires it for destructive, bulk, or
difficult-to-reverse operations. This is a defensible stricter rule, but the
scope and meaning of “preview” and “confirm” are not defined.

**Questions**

- Is confirmation required for every write, including ordinary creates and
  links, or only for higher-risk operations?
- What exact payload, destination, and side effects must the preview display?
- Can the operator edit the preview, and how is the final payload validated?
- How long is a preview valid? Must it be refreshed when Jira/Confluence
  metadata or permissions change?
- How does the UI prevent double-submission while a request is pending?

### C-09. Define duplicate prevention, retries, and recovery

**References**: Constitution — Reliable External-Service Operations; Edge
Cases; FR-010, FR-014; SC-002, SC-006.

SC-002 requires exactly one external record for a confirmed create. FR-014
avoids automatic retry when the outcome is uncertain. The specification does
not define how the app determines whether a timed-out create succeeded, or
how an operator safely resumes a partial run. Exactly-once behavior may not
be achievable if the external API accepts a write but the response is lost.

**Questions**

- What constitutes a duplicate: the same confirmation, same run/request ID,
  identical field values, or something else?
- Should the app use idempotency keys, query for a matching record, or require
  operator reconciliation when a write outcome is uncertain?
- Can operators retry a failed step, resume a partial run, or start a new
  run? Which steps are eligible?
- Should the app attempt compensating actions (such as deleting a newly
  created record) after a later step fails, or leave the successful change
  and report it?
- What status transitions and operator actions are required for pending,
  running, succeeded, failed, partial, and uncertain runs?

### C-10. Define connection and record permissions

**References**: Constitution — Secure Integration by Default; FR-001–FR-003,
FR-006, FR-009, FR-012.

The app's own authorization and the permissions of the connected Atlassian
identity are separate checks. The draft does not state how they combine.

**Questions**

- Must an operator be authorized by both the app and Atlassian for every
  action?
- Are available projects, issue types, and spaces filtered by the connected
  identity's permissions?
- Can users see a record reference from a run if they later lose Atlassian
  access?
- Are access denials checked at preview time, submission time, or both?

### C-11. Define run-history content, retention, and deletion

**References**: FR-011, FR-017; Assumption A-006; Constitution — Observable
and Usable Product.

FR-011 mandates retained history, but the retention period is undecided.
“Safe summary” and the permitted content of a run record are undefined;
templates and request payloads may contain sensitive project information.

**Questions**

- Which request fields, response fields, error details, and external record
  URLs may be stored?
- Are run records visible to the initiating operator only, or to a team/admin?
- How long are run records retained, and can they be deleted or exported?
- Are user-initiated writes required to be auditable beyond ordinary
  operational history?
- What data must be removed when a user or connection is deleted?

### C-12. Define integration failure behavior

**References**: Constitution — Reliable External-Service Operations; Edge
Cases; FR-010, FR-013–FR-015, FR-017; SC-004.

The specification names failure classes but does not define user-visible
behavior, retry limits, timeout expectations, or escalation paths.

**Questions**

- Which failures are retryable, and what retry/backoff limits apply?
- How long may a run remain pending before it is considered timed out?
- How are rate limits, permission errors, validation errors, and service
  outages distinguished for the operator?
- If PostgreSQL becomes unavailable before or after an external side effect,
  how is the run recovered and reconciled?
- What correlation information is exposed to users for support without
  exposing sensitive data?

## P2 — Decisions Needed Before Release (Proposed Answers Below)

### C-13. Define measurable non-functional targets

**References**: Constitution — Observable and Usable Product; Success
Criteria; Needs Clarification Before Planning.

The success criteria primarily test behavior but set no product-level targets
for latency, scale, availability, accessibility, or browser support.

**Questions**

- How many operators, Atlassian sites, and runs per day must be supported?
- What response-time target applies to app operations, excluding time spent
  waiting for Atlassian?
- What availability, recovery, and backup/restore expectations apply?
- Which browsers and viewport sizes are in scope?
- What accessibility standard and verification level are required?

### C-14. Define deployment and operations

**References**: Constitution — Technical Constraints; Assumptions A-008.

“PostgreSQL 15 via Docker” does not say whether Docker is for local
development, production, or both. The specification has no deployment,
migration, backup, or runtime-configuration requirements.

**Questions**

- Is Docker Compose expected to run only PostgreSQL or the frontend and
  backend as well?
- Where will the application run, and who operates it?
- What is the required process for database migrations, backups, restore, and
  upgrades?
- Which environment variables and deployment settings must be documented?
- Are health checks, structured logs, metrics, or alerting required?

### C-15. Define the test environments and acceptance process

**References**: Constitution — Verify Behavior at the Right Boundaries;
User Stories; FR-018; Success Criteria.

FR-018 requires tests without production access, while the independent tests
and SC-002 refer to external-service behavior. These are compatible if
deterministic mocks and/or non-production Atlassian sites are specified, but
the required test environment is not.

**Questions**

- Will acceptance use mocks, dedicated Jira/Confluence test sites, or both?
- Who supplies and maintains test credentials and representative projects,
  issue types, spaces, and permissions?
- Which behaviors must be contract-tested against Atlassian APIs?
- What test results are required before a feature or release is accepted?

## Cross-Document Consistency and Specification Quality

1. **The technology stack is consistent.** Both documents specify React 18
   with Vite, Node.js with Express, and PostgreSQL 15 via Docker.
2. **Credential architecture is unresolved, not yet contradictory.** The
   constitution permits environment-based configuration or an approved secret
   store; the specification models user-configured connections with protected
   credential references. Decide whether credentials are application-wide or
   per-operator and where they are stored before designing the connection
   entity.
3. **Run-history policy is incomplete across both documents.** The constitution
   requires useful diagnostics without unnecessary sensitive content. FR-011
   requires retention, while A-006 leaves both duration and request/response
   content open. Define the data policy before implementation.
4. **Typed implementation is ambiguous.** The constitution says to prefer
   “typed” components, but the stack does not say whether TypeScript is
   required or whether JavaScript with runtime validation/JSDoc is acceptable.
5. **Template capability is implied but not specified.** Templates appear in
   scope, user stories, FR-003/FR-006 wording, an entity, and edge cases, but
   there are no explicit template-management requirements or acceptance
   scenarios.
6. **“Exactly one” needs a realizable definition.** SC-002 can be tested for
   ordinary successful requests, but its guarantee under lost responses,
   concurrent submissions, or manual retries is not defined. Align it with
   FR-014 and the recovery policy from C-09.
7. **Some requirements are quality constraints rather than user-facing
   functional behavior.** FR-002, FR-013–FR-018 contain security, reliability,
   and testability requirements. They are valid constraints, but should be
   separated or tagged as non-functional requirements if the project needs
   traceable quality attributes.
8. **Acceptance coverage is uneven.** Stories 1–3 have no scenarios for
   disconnected dependencies, stale previews, concurrent submissions, or
   uncertain write outcomes. Story 4 does not define which system stores the
   link. Story 5 does not define retention, filtering, or visibility rules.
9. **Several terms need definitions before they can be tested.** These include
   “required capabilities,” “supported page format,” “safe summary,”
   “partial completion,” “valid preview,” “configured connection,”
   “authorized operator,” and “actionable error.”
10. **Success criteria lack operational targets.** SC-001–SC-006 are useful
    test assertions, but none defines a latency, scale, availability, or
    operator task-completion target. Add such outcomes only after the expected
    deployment and user base are known.
11. **The specification is broad for one feature spec.** It contains several
    separately deployable workflows. After C-01 is answered, consider keeping
    this as a product-level scope document and creating focused Spec Kit
    feature specifications for the independently planned workflows.
12. **The branch identifier is provisional.** `[001-jira-confluence-automation]`
    is a proposed branch name, not evidence that a branch exists. Assign the
    actual feature number/name when the work is selected.

## Proposed Answers to All Clarifications

These are conservative defaults to make the current MVP spec actionable. They
are not claims about requirements the user has confirmed.

### C-01. MVP workflows

- Include all three assumed workflows: create a Jira issue, create a
  Confluence page, and add a Jira-to-Confluence link.
- Treat the workflows as operator-driven forms/templates; do not infer,
  generate, or synchronize project data automatically.
- Prioritize connecting services and the two independent create workflows as
  P1. Linking existing records is P2.
- Exclude updates, comments, attachments, status transitions, scheduled
  triggers, bulk operations, arbitrary scripts, and automatic multi-step
  workflows from v1.
- Keep this document as the MVP-level spec; split individual workflows into
  focused Spec Kit feature specs before implementing them.

### C-02. Atlassian targets

- Target Jira Cloud and Confluence Cloud only.
- Support one Jira Cloud site and one Confluence Cloud site for one
  organization in v1.
- Exclude Data Center, multiple sites, and cross-organization tenancy from v1.

### C-03. Application identity and access

- Use the organization's existing OpenID Connect identity provider; do not
  add local passwords or a new identity provider in v1.
- Use a single-organization model with two application roles: **Admin** and
  **Operator**.
- Admins manage the shared connections and templates and can view all runs.
  Operators can run workflows and view their own runs and published templates.
- Provision users through an IdP-managed group or allow-list. Deactivation at
  the IdP removes application access; retain the user's run metadata only
  until the run-history retention period expires.
- Shared connections remain available when an Operator is deactivated. If the
  Admin identity used to authorize an integration is removed, an active Admin
  must reauthorize that connection.

### C-04. Atlassian connections and credentials

- Use Atlassian Cloud OAuth 2.0 authorization for one shared, least-privilege
  integration identity per product. Connections are organization-wide and
  Admin-managed; operator actions are attributed to the application user in
  run history.
- Store refresh/access tokens encrypted at rest in PostgreSQL. Keep the
  encryption key outside source control and supply it at runtime through a
  Docker secret or equivalent deployment secret mechanism.
- Use the provider's refresh-token rotation behavior. Make the encryption key
  rotateable, document re-encryption during key rotation, and revoke/delete
  stored tokens when a connection is revoked or removed.
- Request only the read/list and create/link permissions required by the
  chosen workflows. Resolve exact OAuth scopes during implementation planning
  against the supported Cloud APIs.
- Connection validation checks authentication and lists accessible projects
  or spaces. It cannot guarantee every write permission; check the actual
  write permission when the operation is submitted. Preview rechecks app
  authorization and the latest available target metadata.
- Show connection states as connected, expired/re-authentication required,
  revoked, or insufficient access. Never return tokens to the browser.

### C-05. Jira issue creation

- Support project selection and Jira-supported issue types discovered from
  the connected site.
- Require project, issue type, and summary. Support description, priority,
  assignee, and labels when available.
- Discover required fields from Jira metadata. If a project requires a field
  the app does not support, block submission and explain the limitation.
- Exclude attachments, comments, transitions, and arbitrary custom fields
  from v1.

### C-06. Confluence pages and templates

- Accept Markdown for page content, sanitize it, and convert it to the
  supported Confluence Cloud page representation. Support headings,
  paragraphs, emphasis, links, ordered/unordered lists, blockquotes, inline
  code, and fenced code blocks; reject raw HTML, macros, and attachments.
- Create pages in the selected space's root; exclude parent pages,
  restrictions, attachments, and page properties from v1.
- Allow Admins to create and publish shared, versioned templates. Operators
  can select and use published versions.
- Templates use named, operator-filled fields only; no expressions, scripts,
  or implicit data lookup. Missing required template values block preview.
- Pin the selected template version to the run so later edits do not change
  an in-progress operation.

### C-07. Jira/Confluence linking

- Linking adds a Jira remote link from an accessible Jira issue to an
  accessible Confluence page URL.
- The relationship is visible from the Jira issue and in the app's run
  result; v1 does not edit the Confluence page to add a reciprocal link.
- Allow linking existing records, whether or not this app created them.
- Do not support unlinking in v1. Require preview and explicit confirmation
  before creating a link.
- This is one external write, not a two-system transaction. Report an
  uncertain result if Jira may have accepted the link but the response or
  local run update is lost.

### C-08. Preview and confirmation

- Require preview and explicit confirmation for every external write,
  including creates and links.
- Show the destination, selected template/version, and all values or content
  that will be sent. Operators may edit the form before confirming.
- Preview is valid for five minutes. Recheck permissions and relevant target
  metadata before submitting; require a new preview if they changed.
- Disable repeat submission while a request is pending and bind confirmation
  to one unique run/request ID.

### C-09. Duplicate prevention and recovery

- Deduplicate retries carrying the same application-generated request ID.
  Separate, newly confirmed runs with identical field values are allowed;
  identical content alone is not proof of a duplicate.
- Do not claim exactly-once delivery to Atlassian. If a write times out after
  it may have been accepted, mark the run **uncertain** and do not retry
  automatically.
- Let an Operator reconcile an uncertain run by checking Atlassian and
  recording the discovered external link/reference, or close it as unresolved
  with a warning that a later operation could create a duplicate.
- Each MVP run contains one external write. Allow a new run after a confirmed
  rejection; do not provide multi-step resume or compensating deletion.
- Use run states **pending**, **running**, **succeeded**, **failed**, and
  **uncertain**. There is no **partial** state in this single-write MVP.

### C-10. Permission checks

- Require both application authorization and the shared Atlassian identity's
  permissions for each operation.
- List only projects, issue types, and spaces visible to the integration
  identity. Recheck app authorization at preview and submission, refresh
  target metadata at preview, and enforce actual write permission when
  submitting to Atlassian.
- Operators can see their own run metadata; Admins can see all run metadata.
  A run link may no longer open if Atlassian access is later revoked; the app
  must not expose external content the user cannot access.

### C-11. Run history

- Store the operation type, initiating app user, timestamps, status, target
  project/space identifiers, returned record identifiers/URLs, and sanitized
  error codes/summaries.
- Do not store credentials, full request/response bodies, or page/issue body
  content in run history or logs.
- Retain run history for 90 days, then delete it automatically. Do not add
  export or per-run deletion UI in v1.
- Run history is operational feedback, not a compliance audit log. Admins
  can view all history; Operators can view their own.
- When a connection is removed, revoke its tokens. Deactivated users' run
  records retain a non-PII deactivated-user identifier until the 90-day
  expiry.

### C-12. Failures and operational recovery

- Apply a 30-second timeout per external request. Retry read-only requests at
  most twice for transient network errors, HTTP 429, and HTTP 5xx responses;
  honor `Retry-After` and use bounded backoff.
- Limit one run to two minutes. If a pre-write read cannot finish within the
  limit, fail the run without writing; if a write times out, mark it uncertain.
- Retry writes only after a response proves the service rejected the request
  without applying it. Never automatically retry an ambiguous write timeout.
- Persist a run intent before making an external write. If PostgreSQL is
  unavailable, do not start a write. If the result cannot be persisted after
  a write, leave the run recoverable and mark it uncertain during
  reconciliation.
- Show a run ID/correlation ID, actionable safe error category, and whether
  the operation is safe to retry. Do not expose tokens or raw provider
  payloads.
- In v1, route support issues to an Admin using the correlation ID and
  redacted logs; do not add automatic alerting.

### C-13. Scale and usability targets

- Size v1 for one organization, up to 10 operators, one site per Atlassian
  product, 100 runs per day, and up to five concurrent runs.
- Target p95 under two seconds for app-only requests, excluding Atlassian
  response time. External requests use the timeout policy in C-12.
- Provide a responsive web UI for current desktop and mobile browsers and
  target WCAG 2.1 AA. Support the latest stable Chrome, Edge, Firefox, and
  Safari releases at the time of each release.
- Make no uptime SLA for the self-hosted MVP. Provide daily database backups,
  with a proposed recovery-point objective of 24 hours and recovery-time
  objective of four hours.

### C-14. Deployment and implementation choices

- Use Docker Compose for the frontend, backend, and PostgreSQL on one host for
  development and the initial self-hosted deployment. TLS termination is
  provided by the host's reverse proxy and is not part of the app.
- Keep PostgreSQL data in a persistent volume. Run versioned migrations as
  an explicit deployment step; document backup and restore procedures.
- Supply secrets outside source control. Provide service health checks and
  structured, redacted logs; defer metrics/alerting to a later release.
- Use TypeScript for frontend and backend code, making the constitution's
  preference for typed components explicit.

### C-15. Test and acceptance environments

- Use deterministic mocks for unit and failure-path tests.
- Use dedicated non-production Jira Cloud and Confluence Cloud sites for
  integration and release smoke tests; never use production accounts or data
  in automated tests.
- Project admins maintain the sandbox accounts, permissions, and representative
  projects/spaces. Use fixtures for repeatable API contract tests.
- Require the relevant automated tests, security checks, and successful
  acceptance scenarios before release.

## Resolutions to Cross-Document Findings

1. The React/Vite, Node/Express, and PostgreSQL 15 stack remains unchanged.
2. The credential model is now an Admin-managed shared Cloud connection with
   encrypted tokens and runtime-only encryption keys.
3. Run-history fields, access, and 90-day retention are defined in C-11.
4. TypeScript is the proposed language choice for both app tiers and is
   recorded in the constitution's technical constraints.
5. Templates are in MVP with an Admin-managed, shared, versioned lifecycle and
   a constrained input model (C-06).
6. The exactly-once claim is replaced with request-ID deduplication and
   explicit uncertain-write recovery (C-09).
7. User-facing capabilities remain functional requirements; security,
   reliability, performance, and testability are grouped under quality
   requirements.
8. Acceptance coverage includes stale previews, duplicate requests, uncertain
   writes, access changes, and run-history visibility.
9. Terms are defined in the specification: **authorized Operator** means an
   authenticated Operator/Admin; **configured connection** is an
   Admin-managed shared OAuth connection; **preview** is the final proposed
   payload and destination, valid for five minutes; **uncertain** means an
   external write may have succeeded but could not be verified; **safe
   summary** excludes credentials and external content bodies; an **actionable
   error** gives a safe category, corrective step, and correlation ID. Each
   v1 run has one external write, so there is no partial-run state.
10. The specification includes the proposed capacity, response-time,
    accessibility, backup, and recovery targets from C-13.
11. This is the MVP-level specification; focused feature specs are required
    before implementation of each workflow.
12. `[001-jira-confluence-automation]` remains a proposed Spec Kit identifier;
    use `[001-jira-confluence-mvp]` if that slug is accepted. No branch is
    implied to exist.

## Adoption

These answers record the approved MVP baseline reflected in
[specification.md](./specification.md) and [constitution.md](./constitution.md).
The owner-approved baseline must be revised explicitly if later implementation
research or stakeholder decisions require changes.
