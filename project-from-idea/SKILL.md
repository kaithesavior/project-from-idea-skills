---
name: project-from-idea
description: Use when a user gives a natural-language project idea and wants it converted into a complete AI-buildable product and engineering plan, or wants Codex to drive the full build from idea to implementation, verification, and handoff. This skill turns vague ideas into product specs, technical architecture, implementation tasks, QA gates, acceptance criteria, and agent handoff prompts.
metadata:
  short-description: Turn an idea into a buildable project plan and execution flow
---

# Project From Idea

## Purpose

Transform a rough project idea into an executable development package, then use that package to guide implementation when the user wants the project built.

The output must be useful to an AI coding agent, not just readable to a human. It should define what to build, how to build it, how to verify it, and what "done" means.

## Operating Modes

- **Brief mode**: The user wants a full product/engineering spec but not code changes yet.
- **Build mode**: The user wants the project created or modified. Produce the brief first, then execute it.
- **Repair mode**: The user already has a project and wants a vague improvement. Convert the idea into a scoped change brief, inspect the repo, implement, test, and verify.

If the user says "build", "make", "create", "implement", "generate the project", "land it", "do the whole flow", or equivalent, default to Build mode.

## Core Rules

1. Match the user's language in user-facing output.
2. Do not treat the first idea as complete. Extract intent, infer missing details, and write assumptions explicitly.
3. Ask questions only when the answer would materially change architecture, legal/safety posture, data model, or product scope.
4. Ask at most 5 clarification questions. If the user does not answer or asks to proceed, continue with reasonable assumptions.
5. Prefer the existing repository's stack and patterns. If no project exists, choose the simplest stack that can fully satisfy the idea.
6. For user-facing apps, specify real screens, states, data, empty states, error states, and responsive behavior.
7. For AI features, specify model role, inputs, outputs, memory, tool use, guardrails, evaluation, and failure behavior.
8. Every feature must map to acceptance criteria and at least one verification method.
9. Keep implementation tasks small enough for an AI agent to execute without guessing ownership or scope.
10. After implementation, verify against the original idea and the generated acceptance criteria.

## Workflow

### 1. Intake

Parse the user's idea into:

- product type
- target users
- core job to be done
- must-have features
- implied constraints
- likely project risks
- unknowns that may block a correct build

If working in an existing codebase, inspect the repo before choosing architecture or file plans.

### 2. Clarify Or Assume

Only ask questions if needed. Prefer questions that collapse many uncertainties, such as:

- Who is the primary user and what must they accomplish first?
- Is this a local prototype, production app, internal tool, or public product?
- Should data persist locally, in a database, or in a third-party service?
- Are accounts, payments, privacy, or admin controls required?
- What platform must it run on first?

If assumptions are made, put them in an **Assumption Ledger** with confidence and impact.

### 3. Load References

Load only the references needed for the current task:

- For the mandatory brief structure, read `references/development-brief-contract.md`.
- For implementation sequencing, read `references/implementation-playbook.md`.
- For final verification, read `references/quality-gates.md`.
- For app-type-specific requirements, read `references/domain-patterns.md`.

### 4. Produce The Development Package

Create a "Master Development Brief" using the contract in `references/development-brief-contract.md`.

The brief must include:

- product definition
- complete feature scope
- user flows and screens
- technical architecture
- data model
- API and integration contracts
- AI behavior specification when relevant
- ordered implementation plan
- QA plan
- acceptance criteria
- agent handoff prompts

For Build mode, write the brief into the workspace if doing so helps execution. Use a concise filename such as `PROJECT_BRIEF.md` unless the repo has a better convention.

### 5. Execute In Build Mode

Use the brief as the source of truth:

1. Create or update the project structure.
2. Implement a thin vertical slice first.
3. Complete core modules in dependency order.
4. Add data persistence and integrations.
5. Add AI behavior and guardrails.
6. Add tests or equivalent checks.
7. Run the app or relevant verification commands.
8. Fix failures.
9. Re-check the acceptance criteria.

Do not leave the project at a planning-only stage when the user asked for implementation.

### 6. Verify

Before final response:

- Confirm which acceptance criteria passed.
- State any criteria not completed.
- State tests/checks run and their result.
- State any assumptions that remain unresolved.
- Provide the local path or URL needed to inspect the result.

When a markdown brief is produced, optionally run the validator with the active Python runtime. In Codex desktop, call `load_workspace_dependencies` first if `python` is unavailable.

```bash
python scripts/validate_brief.py path/to/PROJECT_BRIEF.md
```

## Output Standards

The generated plan must be specific enough that another AI agent could implement it without asking broad follow-up questions.

Avoid:

- vague labels like "user-friendly UI" without concrete interaction details
- features that do not map to implementation tasks
- implementation tasks without file/module ownership
- acceptance criteria that cannot be tested
- architecture choices that are not justified by the idea or repo

Prefer:

- exact screens and states
- exact data entities and fields
- exact API request/response shapes
- exact AI prompt roles and safety limits
- ordered task cards
- measurable acceptance criteria

## Final Response Pattern

For Brief mode, summarize where the generated brief is and what it contains.

For Build mode, summarize:

- what was built
- key files changed
- verification performed
- any incomplete criteria or risks
- how to run or inspect the project
