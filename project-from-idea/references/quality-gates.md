# Quality Gates

Use these gates before calling a generated brief or implementation complete.

## Brief Quality Gate

The brief passes only if:

- idea is reduced to a clear product goal
- assumptions are explicit
- MVP and non-goals are explicit
- every screen has states and interactions
- every P0 feature has acceptance criteria
- data entities and contracts are implementable
- API or internal contracts include errors
- AI behavior has a concrete input/output contract when relevant
- implementation tasks are ordered and scoped
- verification methods exist for each acceptance criterion

## Build Quality Gate

The implementation passes only if:

- app runs with documented commands
- primary flow works end to end
- P0 acceptance criteria pass
- empty/loading/error states exist where relevant
- invalid inputs are handled
- persisted data survives expected reload/session boundaries
- UI does not have obvious overlap or unreadable text
- AI outputs are validated or safely handled
- secrets are not hardcoded
- tests/checks have been run or the limitation is documented

## Frontend Gate

For UI projects, check:

- first screen is the actual product experience, not a generic marketing page unless requested
- navigation is clear
- primary action is visible
- text fits on mobile and desktop
- controls match expected UI patterns
- loading, empty, error, and success states are represented
- layout has stable dimensions for repeated or fixed-format elements
- color and typography choices fit the product domain
- no visible instructional filler explains the UI unnecessarily

## AI Gate

For AI products, check:

- system role is specified
- user input boundaries are clear
- output schema is defined
- malformed model output has fallback handling
- sensitive data handling is described
- refusal or safe completion behavior is defined
- cost or rate limits are considered when relevant
- deterministic mock exists if real API is not configured

## Security And Privacy Gate

Check when relevant:

- authentication is required for private data
- authorization boundaries are explicit
- user input is validated
- generated content is escaped or sanitized
- secrets are in environment variables
- logs avoid sensitive data
- deletion/export needs are addressed

## Acceptance Matrix

Use this table during final verification:

| Criteria ID | Expected behavior | Evidence | Status | Notes |
| --- | --- | --- | --- | --- |

Statuses:

- Pass
- Partial
- Fail
- Not run

Do not mark criteria as Pass without evidence.
