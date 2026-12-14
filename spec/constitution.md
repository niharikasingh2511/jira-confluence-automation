# Project Constitution

## Purpose

This constitution governs the Jira/Confluence automation project. It defines
the principles that product specifications, implementation plans, code, and
tests must follow.

## Core Principles

### 1. Safe, Explicit Automation

- Make every operation's target and expected effect clear to the user.
- Require explicit confirmation before destructive, bulk, or otherwise
  difficult-to-reverse actions.
- Prefer previewable changes and reversible operations where the Jira or
  Confluence API allows them.
- Do not silently report success when an operation failed or only partly
  completed.

### 2. Secure Integration by Default

- Use supported Jira and Confluence APIs; do not rely on undocumented behavior
  or UI scraping when a suitable API exists.
- Store credentials and tokens outside source control, using environment-based
  configuration or an approved secret store.
- Apply least privilege, validate authorization on the server, and never expose
  credentials in responses, logs, or client-side code.
- Treat user input and content returned by external services as untrusted.

### 3. Reliable External-Service Operations

- Handle timeouts, rate limits, pagination, and transient failures explicitly.
- Retry only when safe; writes must be idempotent or protected against duplicate
  effects where practical.
- Surface partial completion and actionable errors rather than masking them.
- Keep external-service behavior behind clear backend boundaries so it can be
  tested without live Jira or Confluence instances.

### 4. Clear Contracts and Maintainable Design

- Keep the React 18 + Vite frontend, Node.js + Express backend, and PostgreSQL
  15 database responsibilities clearly separated.
- Validate API inputs and outputs, use consistent error responses, and document
  externally observable behavior.
- Use reviewed, versioned database migrations; preserve data and provide a
  deliberate rollback or recovery strategy for schema changes.
- Prefer simple, typed, well-tested components over duplicated or hidden
  business logic.

### 5. Verify Behavior at the Right Boundaries

- Add focused automated tests for new behavior and regressions.
- Test business rules and failure paths without requiring external services.
- Use integration tests for backend/database behavior and end-to-end tests for
  critical user workflows where practical.
- Do not mark work complete until relevant tests pass and user-visible behavior
  matches the specification.

### 6. Observable and Usable Product

- Provide useful status and error feedback for automation runs, including
  partial results when applicable.
- Log enough operational context to diagnose failures while excluding secrets
  and unnecessary sensitive content.
- Keep interfaces accessible, responsive, and consistent with existing project
  patterns.

## Technical Constraints

- Frontend: React 18 with Vite.
- Backend: Node.js with Express.
- Language: TypeScript for frontend and backend code.
- Database: PostgreSQL 15, run via Docker.
- Keep configuration environment-specific and document required variables
  without committing secret values.
- Pin or constrain dependencies and use reproducible development and test
  commands.

## Development Workflow

- Every feature begins with a specification describing user scenarios,
  requirements, and acceptance criteria.
- Plans must identify affected components, external API interactions, data
  changes, security considerations, and verification steps.
- Break implementation into reviewable tasks that trace back to requirements.
- Update relevant specifications and documentation when behavior or contracts
  change.
- Changes that affect permissions, credentials, data retention, or irreversible
  external operations require explicit security and failure-mode consideration.

## Governance

- This constitution takes precedence over conflicting feature-level plans.
- Amend it when project-wide principles or technical constraints change; record
  the reason and review affected specifications and plans.
- When a requirement conflicts with this constitution, resolve the conflict
  before implementation rather than weakening a principle implicitly.

## Amendment History

- **1.1.0 (2026-12-14)**: Added TypeScript as a proposed language constraint
  to make the typed-code principle concrete for this MVP. Owner approval is
  pending.

- **Version**: 1.1.0
- **Status**: Amended (proposed)
