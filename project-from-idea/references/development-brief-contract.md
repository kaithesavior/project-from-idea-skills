# Development Brief Contract

Use this contract when generating a Master Development Brief. Keep the user's language for prose, but use precise engineering terms for modules, files, data, and APIs.

## Required Heading Structure

```markdown
# Master Development Brief

## 1. Idea Snapshot
## 2. Assumptions and Open Questions
## 3. Product Definition
## 4. User Experience and Screens
## 5. Functional Requirements
## 6. Non-Functional Requirements
## 7. Technical Architecture
## 8. Data Model
## 9. API and Integration Contracts
## 10. AI Behavior Specification
## 11. Implementation Plan
## 12. Test and QA Plan
## 13. Acceptance Criteria
## 14. Deployment and Operations
## 15. Agent Handoff Prompts
```

Do not omit sections. If a section is not relevant, explain why and mark it as intentionally minimal.

## Section Requirements

### 1. Idea Snapshot

Include:

- one-sentence concept
- project type
- primary user
- core outcome
- platform target
- success definition

### 2. Assumptions and Open Questions

Use two tables:

Assumption Ledger:

| Assumption | Confidence | Impact if wrong | How to validate |
| --- | --- | --- | --- |

Open Questions:

| Question | Why it matters | Default if unanswered |
| --- | --- | --- |

Keep questions limited to high-impact unknowns.

### 3. Product Definition

Include:

- problem statement
- target users and personas
- jobs to be done
- value proposition
- MVP scope
- explicit non-goals
- future extensions

### 4. User Experience and Screens

For each screen or major surface, specify:

- purpose
- entry points
- visible content
- controls and interactions
- loading state
- empty state
- error state
- success state
- responsive behavior
- accessibility notes

Include primary user flows as ordered steps. For frontend projects, include visual direction, layout density, navigation, component inventory, and design constraints.

### 5. Functional Requirements

Use stable IDs:

| ID | Requirement | Priority | User value | Acceptance link |
| --- | --- | --- | --- | --- |

Priorities:

- P0: must exist for the product to work
- P1: important but not blocking the first usable version
- P2: polish, analytics, or expansion

### 6. Non-Functional Requirements

Cover only relevant items:

- performance
- reliability
- privacy
- security
- accessibility
- responsiveness
- observability
- maintainability
- browser/device support
- offline behavior

Each requirement must be measurable or inspectable.

### 7. Technical Architecture

Include:

- selected stack and reason
- repo structure
- module boundaries
- state management
- routing
- persistence
- authentication/authorization when relevant
- background jobs when relevant
- third-party services
- environment variables
- configuration
- build and run commands

If working in an existing repo, align this section to actual files and conventions.

### 8. Data Model

Define entities with fields:

| Entity | Field | Type | Required | Notes |
| --- | --- | --- | --- | --- |

Also include:

- relationships
- indexes or lookup keys when relevant
- validation rules
- retention/deletion behavior
- seed data or sample records when useful

### 9. API and Integration Contracts

For each endpoint, action, event, or integration:

- name
- purpose
- method and path if HTTP
- auth requirement
- request shape
- response shape
- errors
- side effects

For local-only apps, define internal function contracts or storage contracts instead.

### 10. AI Behavior Specification

Use this section when the product includes AI. Otherwise, state "No AI behavior required."

Include:

- AI role
- user inputs
- system instructions
- output schema
- memory/context rules
- tools or retrieval sources
- safety boundaries
- refusal/fallback behavior
- streaming behavior if relevant
- evaluation examples
- cost/latency constraints

Do not leave AI behavior as "call an LLM". Define the actual contract.

### 11. Implementation Plan

Use task cards. Each task must be executable by an AI coding agent.

Task card format:

```markdown
### Task N: Title

- Objective:
- Owned files/modules:
- Dependencies:
- Steps:
- Acceptance checks:
- Verification command:
```

Order tasks by dependency. Start with project setup and a thin vertical slice.

### 12. Test and QA Plan

Include:

- unit tests
- integration tests
- UI/browser checks
- AI behavior checks
- accessibility checks
- regression checks
- manual smoke test script

If automated tests are not feasible, define deterministic manual checks.

### 13. Acceptance Criteria

Use a traceable checklist:

| ID | Criteria | Maps to requirement | Verification |
| --- | --- | --- | --- |

Acceptance criteria must be binary or objectively inspectable.

### 14. Deployment and Operations

Include:

- local run steps
- build steps
- deployment target
- required secrets
- migration steps
- rollback or reset steps
- monitoring/logging if relevant

For prototypes, keep this lightweight but still runnable.

### 15. Agent Handoff Prompts

Provide copy-ready prompts:

- Product/spec refinement prompt
- Implementation prompt
- QA/review prompt
- Bugfix prompt

Each prompt must include the brief as the source of truth and tell the agent to verify against acceptance criteria.

## Completion Bar

A brief is complete only if:

- every P0 feature has implementation tasks
- every P0 feature has acceptance criteria
- every acceptance criterion has a verification method
- screens include empty/loading/error states
- data and API contracts are specific enough to implement
- AI behavior, if present, has inputs, outputs, guardrails, and fallback behavior
