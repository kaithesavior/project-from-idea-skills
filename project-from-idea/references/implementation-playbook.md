# Implementation Playbook

Use this playbook when the user wants the idea implemented, not just specified.

## Phase 0: Repo Orientation

Before writing code in an existing repo:

- inspect package/config files
- identify framework, language, and build commands
- inspect app entry points and routing
- inspect existing styles, components, and state patterns
- inspect tests and lint setup
- check git status before editing

Prefer existing patterns over new abstractions.

## Phase 1: Stack Choice For Empty Workspaces

Choose the simplest stack that satisfies the idea.

- Static HTML/CSS/JS: tiny local tools, landing pages, simple prototypes.
- Vite + React + TypeScript: interactive browser apps, dashboards, AI frontends, tools.
- Next.js or equivalent full-stack framework: routing, server rendering, auth, persistent backend, production app needs.
- Node/Express or FastAPI: API-first tools, integrations, background processing.
- SQLite: local prototypes and simple persistent apps.
- Postgres: multi-user production data, relational workflows, reporting.

Avoid adding services, auth, payments, queues, or databases unless the idea needs them.

## Phase 2: Vertical Slice

Build the smallest complete user path first:

1. app shell or entry point
2. one screen
3. one real interaction
4. one persistence or mock data path
5. one verification check

This proves the stack, layout, state, and run command before expanding.

## Phase 3: Core Feature Buildout

Implement in this order unless the brief says otherwise:

1. data model and seed/sample data
2. app routing/navigation
3. primary screens
4. core domain logic
5. persistence and API integrations
6. AI behavior and guardrails
7. secondary screens
8. settings/admin flows
9. error handling and empty states
10. responsive polish

## Phase 4: AI Feature Implementation

For AI products:

- isolate prompt construction from UI code
- define typed input and output contracts
- validate model output before using it
- provide fallback behavior for malformed or unsafe outputs
- keep user-provided content separate from system instructions
- log or expose useful debug information in development only
- include representative AI behavior test cases

If real API access is unavailable, implement a clear adapter boundary and a deterministic mock that matches the final contract.

## Phase 5: Task Card Execution

For each task card:

- read owned files first
- make scoped edits
- run the verification command if available
- fix failures before moving on
- update the brief or task notes only when reality changed

Do not silently change product scope during implementation. If a change is necessary, record it as an assumption or deviation.

## Phase 6: Verification Loop

Run the strongest available checks:

- build
- tests
- lint/typecheck
- browser smoke test
- screenshot review for UI work
- manual smoke script
- acceptance criteria checklist

If a check cannot run, state why and provide the next best evidence.

## Phase 7: Handoff

Final handoff should include:

- what was implemented
- changed files
- commands run
- passing/failing checks
- run instructions
- known gaps
- unresolved assumptions

## Implementation Discipline

Strong project execution means:

- no orphan features outside the brief
- no unverified "done"
- no broad rewrites when local changes suffice
- no hidden dependency on unavailable services
- no vague task ownership
- no final answer that omits run or verification status
