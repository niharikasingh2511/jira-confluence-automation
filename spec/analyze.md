# Task Analysis: Jira/Confluence Automation MVP

## Scope and Method

Reviewed `spec/tasks.md` against `spec/specification.md`, `spec/plan.md`,
`spec/constitution.md`, and `spec/clarify.md`.

- Tasks: 48.
- Complexity is an implementation and verification estimate, not a calendar estimate.
- **Low**: localized implementation or configuration.
- **Medium**: multiple components, state transitions, or provider interactions.
- **High**: cross-cutting security/reliability behavior or several external and data boundaries.

## Task Assessment

| Task | Complexity | Primary risks | Key dependencies |
|---|---|---|---|
| T001 | Medium | Unapproved assumptions can invalidate all later work. | None |
| T002 | High | OAuth scope/API behavior may differ by Cloud product; test credentials may be unavailable. | T001 |
| T003 | Medium | Tool or callback choices may be incompatible; scope should remain isolated and small. | T001 |
| T004 | High | Missing contract or entity definitions cause interface and migration churn. | T002, T003 |
| T005 | Medium | Workspace layout or package-manager choices may block scripts and CI. | T001-T004 |
| T006 | Medium | Frontend setup drift from React/Vite conventions or test tooling. | T005 |
| T007 | Medium | API scaffold could accidentally expose external write routes or unsafe defaults. | T005 |
| T008 | High | Compose networking, health checks, persistent volumes, or secret examples may fail across hosts. | T005-T007 |
| T009 | High | Migration rollback/data loss; schema must support every cross-cutting run/template/connection case. | T008 |
| T010 | High | Role mapping, revoked-group behavior, and callback/session security can create authorization gaps. | T007, T009, T003 |
| T011 | Medium | Error categories and validation must match one reviewed contract. | T007, T004 |
| T012 | High | Logs or health endpoints can leak credentials or body content. | T008, T011 |
| T013 | High | Crash consistency and DB failure must prevent writes; duplicate replay must be atomic. | T009, T011 |
| T014 | Medium | Preview binding, expiry, edit invalidation, and replay semantics must be atomic. | T010, T013 |
| T015 | Medium | CI scope or missing checks could give false release confidence. | T006-T014 |
| T016 | High | OAuth state/callback replay and cross-site/redirect mistakes are security-sensitive. | T010, T011, T002 |
| T017 | High | Token encryption, refresh rotation, key re-encryption, and revocation require careful failure handling. | T009, T016, T003 |
| T018 | High | Jira pagination/metadata variations and connection-state classification. | T016, T017, T002 |
| T019 | High | Confluence pagination and connection-state classification. | T016, T017, T002 |
| T020 | Medium | Admin/Operator UI boundaries and actionable state without secret exposure. | T010, T018, T019 |
| T021 | High | Acceptance must cover real authorization, filtering, pagination, redaction, and provider failures. | T018-T020 |
| T022 | High | Immutable versions, publish/retire state, placeholder semantics, and role enforcement. | T009-T011, T021 |
| T023 | Medium | UI must prevent template administration for Operators and show version history accurately. | T022 |
| T024 | High | Jira metadata varies by project/issue type; unsupported required fields must block safely. | T018, T021 |
| T025 | Medium | Client/API validation drift and accessible-project filtering. | T020, T023, T024 |
| T026 | Medium | Any edit must invalidate the preview and pending confirmation must be guarded. | T014, T025 |
| T027 | High | Ambiguous writes, metadata changes, DB failure, and replay deduplication. | T013, T014, T018, T021, T024 |
| T028 | High | Broad failure matrix and provider nuance may make tests flaky or incomplete. | T025-T027 |
| T029 | High | Sanitizer/parser correctness, XSS, external content, and approved Confluence representation. | T003, T011, T021 |
| T030 | High | Confirmed write safety, accessible-root targeting, and run-result persistence. | T013, T014, T019, T021, T022, T029 |
| T031 | Medium | Preview must match exact sent content; unsupported content and expiry need clear UI behavior. | T020, T023, T029, T030 |
| T032 | High | Unsafe Markdown, revocation, replay, and uncertain-write coverage. | T029-T031 |
| T033 | Medium | Existing Jira issues and Confluence pages need searchable/selectable APIs and stable URLs. | T018, T019, T020, T021, T014 |
| T034 | High | Remote-link API semantics, replay, permissions, and ambiguous response loss. | T013, T014, T018, T019, T021 |
| T035 | Medium | Tests must prove no reciprocal Confluence edit and Jira-visible outcome. | T033, T034 |
| T036 | Medium | Role filtering and safe history must prevent secret/body leakage. | T013, T027, T030, T034 |
| T037 | Medium | UI must consistently expose safe errors and not imply that uncertain writes succeeded. | T036 |
| T038 | High | Reconciliation needs verification/audit rules without storing provider payloads or success-shaped fallbacks. | T036, T037 |
| T039 | High | Boundary-date deletion and de-identification must not change unrelated history. | T009, T036 |
| T040 | High | Recovery leases, restart races, stale runs, and avoiding repeated writes. | T013, T027, T030, T034 |
| T041 | Medium | Lifecycle tests need deterministic time and provider/DB failure control. | T036-T040 |
| T042 | High | End-to-end external workflows are cross-service, environment-dependent, and security-sensitive. | T021, T028, T032, T035, T041 |
| T043 | High | Security coverage must include every credential, confirmation, replay, and redaction boundary. | T042 |
| T044 | Medium | Synthetic load may not represent Cloud latency or real concurrency; app-only threshold must exclude external waits. | T042 |
| T045 | High | Browser/viewpoint coverage and WCAG evidence may require manual and automated verification. | T042 |
| T046 | High | RPO/RTO may be infeasible; key re-encryption and revoked-token cleanup need repeatable proof. | T017, T039, T042 |
| T047 | Medium | Deployment docs must stay synchronized with Compose, migrations, secrets, and run support. | T008, T046 |
| T048 | High | Traceability and owner acceptance can be incomplete or inconsistent. | T042-T047 |

## Cross-Document Findings

### Critical blockers

- **Owner approval is not complete.** `clarify.md` and `T001` state that all
  decisions remain proposed. T001 is a hard Phase 0 gate, and no implementation
  should proceed until it is accepted.
- **The planned research and contract artifacts do not exist.** Missing:
  `spec/research.md`, `spec/api-contract.md`, and `spec/data-model.md`.
  They are required by T002-T004 before scaffolding and implementation.
- **Atlassian write behavior is not verified.** T002 is needed to prove exact
  Jira fields, Confluence representations, remote-link APIs, scopes, refresh
  behavior, pagination, and write-timeout semantics.
- **Existing-record selection is under-specified.** T033 requires selecting
  accessible Jira issues and Confluence pages, but T018 covers only projects
  and issue types and T019 covers only spaces. No task defines Jira issue search
  or Confluence page search/list APIs, pagination, or stable ID/URL lookup.
- **Run-recovery lease is not fully defined in task artifacts.** T040 requires
  runs running longer than two minutes to become uncertain, but no named task
  explicitly adds lease fields, scheduling, or a recovery trigger to T009.
  T013 should own the storage and T040 the recovery mechanism, with migration
  support made explicit.

### High risks

- **Exactly-once language is not a provider guarantee.** The documents
  consistently replace exactly-once with request-ID deduplication and uncertain
  reconciliation. This is a sound constraint, but T027/T034/T035 must test
  timeout and replay separately rather than claiming provider-side exactly-once.
- **OAuth and encryption are unusually coupled.** T016, T017, T018, and T019
  depend on one another indirectly. T017 must include both provider refresh
  and application key re-encryption paths; T002 must define supported providers
  and scopes before implementation.
- **Run result persistence after a remote write is not modeled as a distinct
  failure state.** T013 prevents writes when DB is unavailable before the
  call, while T040 handles stale recovery, but T027/T030/T034 and T038 need
  explicit behavior for remote success with a lost local result.
- **Template lifecycle has no placeholder grammar.** T022/T029/T030 require
  named fields and missing-value rejection, but the allowed syntax, escaping,
  field types, and immutable snapshot format belong in T004/T002 and are not
  currently named in the task acceptance criteria.
- **Jira required-field support is a provider-metadata boundary.** T024 blocks
  unsupported required fields, but custom fields, field option formats,
  assignee identity formats, and issue-type required metadata require T002
  verification and T004 API definitions.
- **Markdown conversion is only partly bounded.** T029 rejects raw HTML,
  macros, and attachments, but the exact approved Confluence storage format,
  link rendering, code-block representation, and sanitizer behavior need
  research-backed contracts.
- **Backup and key rotation need executable evidence.** T046 defines runbooks,
  but not backup automation, scheduling, restore automation, or key rotation
  cutover. The plan's daily backup/RPO/RTO and key-rotation requirements need
  operational implementation or a documented manual procedure.

### Contradictions or ambiguity

- **Branch identifiers differ historically but are now mostly consistent.**
  `clarify.md` retains `[001-jira-confluence-automation]` as a historical
  proposed slug; `specification.md`, `plan.md`, and `tasks.md` use
  `[001-jira-confluence-mvp]`. Since no branch is implied, T001/T048 should
  record one canonical identifier.
- **Page/root behavior is clear but parent-page support is absent.** Root-level
  creation is in scope and parent pages are out of scope. T030/T031 should
  explicitly reject or not expose parent selection.
- **Template ownership is clear but no direct per-template access matrix
  is stated.** T022 says shared Admin-managed templates, published versions
  for Operators. T004 should define exact list/read/create/update/publish/retire
  permissions and 404 vs 403 behavior.
- **Run history is operational, not a compliance audit.** T038 reconciliation
  is audited in run metadata, while T039 de-identifies users. The data-model
  contract should distinguish reconciliation metadata from audit requirements
  and avoid provider payload retention.
- **T009 says migrations can be rolled back without losing unrelated data.**
  The constitution requires deliberate rollback or recovery but does not
  explicitly require schema rollback. T004/T009 should define whether a
  migration rollback is supported or whether forward recovery is the approved
  strategy.
- **T015 CI scope names only Jira/Confluence project paths.** The exact CI
  path/glob must include all relevant code, tests, migrations, and lockfiles
  while excluding unrelated `team-notes/`.
- **T048 maps all functional/quality requirements, but no task maps
  requirements to concrete IDs.** T004 should include requirement traceability
  fields or T048 must create a matrix. Otherwise T048 acceptance is hard to
  measure.

## Missing artifacts

| Artifact | Required by | Why needed |
|---|---|---|
| `spec/research.md` | T002, T003 | Cloud API/OAuth findings and implementation choices |
| `spec/api-contract.md` | T004, T011, T048 | Stable routes, authorization, errors, preview/run states |
| `spec/data-model.md` | T004, T009, T048 | Entities, relations, indexes, retention/de-identification |
| Focused Jira workflow spec | Clarify C-01 and plan | Independent P1 implementation and acceptance |
| Focused Confluence workflow spec | Clarify C-01 and plan | Independent P1 implementation and acceptance |
| Focused linking workflow spec | Clarify C-01 and plan | P2 remote-link behavior and acceptance |
| Run/reconciliation state document | T013, T036-T040 | Lease, state transitions, timeouts, and recovery actions |
| Existing-record lookup contract | T033-T035 | Jira issue and Confluence page search/select behavior |
| Template schema/placeholder contract | T022-T023, T030-T031 | Syntax, field types, validation, immutable snapshot |
| Backup/restore and key runbooks | T046-T047 | Deliverable procedures and verification evidence |

## Dependency gaps and suggested task updates

- Add T002 findings for exact OAuth scopes and API calls before T016/T017.
- Add issue/page search tasks to US4, or extend T018/T019 with accessible
  record lookup. T033 cannot be accepted from project/space discovery alone.
- Add an explicit migration/lease dependency from T009 to T040 and from T013
  to stale-run recovery.
- Add a template-schema artifact and test contract to T004; make T022 validate
  against it.
- Add a lost-local-result reconciliation case to T027, T030, T034, and T041,
  distinct from an external timeout.
- Add explicit migration rollback/forward-recovery policy to T009 acceptance.
- Add backup scheduling/automation verification to T046 rather than limiting
  it to a runbook.
- Add a canonical requirement traceability matrix to T048 and preserve all
  superseded assumptions in `spec/clarify.md`.

## Readiness Verdict

The task list is internally organized and strongly aligned with the proposed
plan, specification, and constitution. It is **not implementation-ready**
until T001-T004 produce the missing decisions/artifacts, T002 verifies the
Cloud APIs, and the existing-record lookup and recovery gaps are resolved.
