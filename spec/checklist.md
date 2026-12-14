# Implementation Checklist: Jira/Confluence Automation MVP

**Compared**: 2026-12-14
**Specification**: [specification.md](./specification.md)
**Evidence limit**: Source files, tests, configuration, and repository state in
the current workspace were inspected. No Jira/Confluence application
implementation exists under `jira-confluence/`.

## Status Definitions

- **No**: No implementation was found.
- **Partial**: Some supporting structure exists, but the requirement is not complete.
- **Unknown**: Implementation may exist outside the inspected workspace, but
  it cannot be established or verified here.
- **Verified**: Source inspection or automated tests demonstrate that the
  behavior works.
- **Not verifiable**: The required implementation or test evidence is absent.

## Functional Requirements

| Requirement | Implemented? | Does it work? | Evidence / gap |
|---|---|---|---|
| FR-001: OIDC sign-in and Admin/Operator role mapping | No | Not verifiable | No OIDC implementation or authentication route exists. |
| FR-002: Admin-managed Jira/Confluence OAuth 3LO connections, validation, and revocation | No | Not verifiable | No Atlassian OAuth, callback, connection, token, or revocation code exists. |
| FR-003: Filter projects, issue types, and spaces by integration permissions | No | Not verifiable | No Jira/Confluence resource discovery code exists. |
| FR-004: Jira issue form fields | No | Not verifiable | No issue form or Jira issue API implementation exists. |
| FR-005: Discover and block unsupported required Jira fields | No | Not verifiable | No Jira metadata discovery or field-validation code exists. |
| FR-006: Confluence title/Markdown page creation in a selected root space | No | Not verifiable | No Confluence page or Markdown implementation exists. |
| FR-007: Shared template create/update/publish/retire lifecycle | No | Not verifiable | No Jira/Confluence application template implementation exists. |
| FR-008: Named template fields and missing-value/script rejection | No | Not verifiable | No template parser or placeholder execution boundary exists. |
| FR-009: Preview, final values, five-minute expiry, edit invalidation, confirmation | No | Not verifiable | No preview service or confirmation state exists. |
| FR-010: Revalidate authorization, Atlassian access, and metadata before writes | No | Not verifiable | No write route or revalidation layer exists. |
| FR-011: Confirmed issue/page creation and external identifier/URL result | No | Not verifiable | No Jira or Confluence write implementation exists. |
| FR-012: Jira remote link to existing Confluence page without reciprocal edit | No | Not verifiable | No remote-link implementation exists. |
| FR-013: Run states and safe error/corrective/correlation/retry information | No | Not verifiable | No run ledger or run display implementation exists. |
| FR-014: 90-day run retention, role visibility, and deactivated-user de-identification | No | Not verifiable | No run-history, cleanup, or user-deidentification implementation exists. |
| FR-015: Immutable template versions for previewed/submitted runs | No | Not verifiable | No template-version persistence exists. |
| FR-016: Request-ID deduplication and pending-submission UI lock | No | Not verifiable | No request-ID or duplicate-submission implementation exists. |
| FR-017: Role and ownership access controls | No | Not verifiable | No application authentication or authorization implementation exists. |
| FR-018: Uncertain-run reconciliation and unresolved/duplicate-risk handling | No | Not verifiable | No reconciliation implementation exists. |

## Quality Requirements

| Requirement | Implemented? | Does it work? | Evidence / gap |
|---|---|---|---|
| NFR-001: Encrypted OAuth tokens, key/refresh rotation, redaction, revocation deletion | No | Not verifiable | No token vault or secret-storage implementation exists. |
| NFR-002: Least privilege and authorization/metadata checks | No | Not verifiable | No authorization or Atlassian provider boundary exists. |
| NFR-003: Pagination, explicit provider failures, 30-second timeout, bounded read retries | No | Not verifiable | No Atlassian clients or timeout/retry policy exists. |
| NFR-004: Safe write retries and uncertain-write handling | No | Not verifiable | No write retry or uncertainty state exists. |
| NFR-005: Content sanitization, redacted logs/history, body privacy | No | Not verifiable | No Markdown sanitizer or structured logging implementation exists. |
| NFR-006: Durable run intent, DB-write gate, run lease/recovery | No | Not verifiable | No database, run service, or recovery process exists. |
| NFR-007: 10-user/100-runs/day/five-concurrency capacity and p95 below two seconds | No | Not verifiable | No benchmark or implementation exists. |
| NFR-008: Docker Compose web/API/PostgreSQL, persistence, migrations, backups/RPO/RTO | No | Not verifiable | The existing `team-notes` Compose/Docker files are empty; no MVP deployment exists. |
| NFR-009: WCAG 2.1 AA UI across supported browsers/viewports | No | Not verifiable | No Jira/Confluence UI exists and no accessibility tests exist. |
| NFR-010: Deterministic mocks, repeatable fixtures, non-production smoke tests | No | Not verifiable | No Jira/Confluence tests or fixtures exist. |
| NFR-011: Health checks, correlation IDs, redacted structured logs | No | Not verifiable | No observability implementation or tests exist. |

## User Story Acceptance Scenarios

| Scenario | Implemented? | Does it work? | Result |
|---|---|---|---|
| US1: Admin connects Jira/Confluence and resources are filtered | No | Not verifiable | No connection UI, OAuth flow, or resource catalog exists. |
| US1: Expired/revoked/insufficient connections show safe state | No | Not verifiable | No connection-state model exists. |
| US1: Operators cannot view/change credentials | No | Not verifiable | No authentication or connection UI exists. |
| US1: Unassigned users are denied | No | Not verifiable | No role enforcement exists. |
| US1: Removed users lose access while run records remain retained | No | Not verifiable | No IdP/session revocation or run retention exists. |
| US2: Accessible Jira project/issue-type issue preview | No | Not verifiable | No Jira form or preview exists. |
| US2: Confirmed issue created once and key/URL shown | No | Not verifiable | No Jira write implementation exists. |
| US2: Unsupported required fields block submission | No | Not verifiable | No Jira metadata validation exists. |
| US2: Expired/changed preview requires refresh | No | Not verifiable | No preview implementation exists. |
| US2: Jira rejection is shown as failure | No | Not verifiable | No Jira provider or error handling exists. |
| US3: Sanitized Markdown preview in an accessible space | No | Not verifiable | No Confluence or Markdown implementation exists. |
| US3: Confirmed page creation and URL result | No | Not verifiable | No Confluence write implementation exists. |
| US3: Missing template fields or unsupported Markdown block preview | No | Not verifiable | No template or content validation exists. |
| US3: Revoked/inaccessible space reports failure | No | Not verifiable | No connection/resource/error handling exists. |
| US4: Jira issue/Confluence page link preview | No | Not verifiable | No issue/page lookup or link UI exists. |
| US4: Confirmed remote link created on Jira | No | Not verifiable | No Jira remote-link implementation exists. |
| US4: Lost response becomes uncertain and no automatic retry occurs | No | Not verifiable | No ambiguous-write handling exists. |
| US5: Run detail displays state, summary, correlation ID, and record references | No | Not verifiable | No run service or UI exists. |
| US5: Admin and Operator history visibility | No | Not verifiable | No run-history authorization exists. |
| US5: Failed/uncertain states show safe next action | No | Not verifiable | No run status/error UI exists. |
| US5: Runs expire after 90 days | No | Not verifiable | No retention scheduler/job exists. |
| US5: Credential/content data is omitted or redacted | No | Not verifiable | No run/log privacy implementation exists. |
| US5: Uncertain runs can be reconciled or unresolved | No | Not verifiable | No reconciliation UI/API exists. |

## Success Criteria

| Criterion | Implemented? | Does it work? | Result |
|---|---|---|---|
| SC-001: End-to-end workflow acceptance against mocks/non-production sites | No | Not verifiable | No MVP acceptance suite exists. |
| SC-002: Request-ID replay deduplication and distinct new runs | No | Not verifiable | No request-ID implementation or tests exist. |
| SC-003: No write before confirmation; stale preview/permissions require refresh | No | Not verifiable | No preview/confirmation implementation exists. |
| SC-004: Outcome-state and safe next-action coverage | No | Not verifiable | No provider failure matrix or UI exists. |
| SC-005: Security tests for roles and secret/body redaction | No | Not verifiable | No security test suite exists. |
| SC-006: Capacity/load and p95 targets measured | No | Not verifiable | No performance test suite or benchmark exists. |
| SC-007: Retention and backup/restore recovery tests | No | Not verifiable | No retention or recovery tests exist. |
| SC-008: Keyboard/WCAG/browser accessibility verification | No | Not verifiable | No UI or accessibility tests exist. |

## Edge Cases

| Edge case | Implemented? | Does it work? | Result |
|---|---|---|---|
| Connection loses access between validation and submission | No | Not verifiable | No Atlassian or authorization recheck exists. |
| Target project or space is deleted/renamed/inaccessible | No | Not verifiable | No target metadata refresh exists. |
| Write timeout after possible acceptance | No | Not verifiable | No uncertain-write state exists. |
| Rate limit or temporary provider outage | No | Not verifiable | No provider retry/rate-limit handling exists. |
| Same request replay or concurrent equivalent confirmations | No | Not verifiable | No request-ID atomicity exists. |
| Remote success with unpersisted local result | No | Not verifiable | No result-persistence recovery exists. |
| Incomplete, unexpected, or oversized provider data | No | Not verifiable | No provider response validation/limits exist. |
| Missing/malformed/unsupported template placeholders | No | Not verifiable | No template implementation exists. |
| Raw HTML, macros, or attachments in Markdown | No | Not verifiable | No Markdown parser/sanitizer exists. |
| Database unavailable during run recording | No | Not verifiable | No database/run write gate exists. |
| Cross-user connection or run access attempt | No | Not verifiable | No application authorization exists. |

## Key Entities

| Entity | Implementation found? | Result |
|---|---|---|
| Application User | No | No application user/role model exists. |
| Integration Connection | No | No Atlassian connection model exists. |
| Automation Template | No | No template model or version table exists. |
| Automation Run | No | No run model or persistence exists. |
| External Record Reference | No | No external reference model exists. |
| Run Step | No | No run-step model exists. |

## Overall Assessment

**No MVP implementation requirements are currently implemented or verified.**

The repository contains planning and specification documents plus an unrelated
empty `team-notes/` project skeleton. None of the Jira/Confluence source,
database migrations, OAuth flows, API routes, UI workflows, tests, deployment
configuration, or operational procedures for this specification are present.

The task state is consistent with this result: T001 is complete, but the
implementation tasks T005-T048 remain unchecked. Until the Phase 0 artifacts
and implementation foundation exist, every functional, quality, and success
criterion that depends on executable behavior remains **Not verifiable**.
