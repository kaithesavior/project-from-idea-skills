# Domain Patterns

Use these patterns to avoid missing domain-specific requirements. Load only the relevant parts into the final brief.

## AI Application

Specify:

- AI task type: chat, generation, extraction, classification, tutoring, planning, search, agentic workflow
- model inputs and output schema
- context sources
- memory rules
- safety boundaries
- deterministic fallback or mock mode
- evaluation examples
- latency and cost expectations

Common screens:

- input/composer
- results/output
- history
- settings
- feedback/evaluation

## SaaS Or Business App

Specify:

- account model
- roles and permissions
- workspace/team structure
- dashboard metrics
- CRUD objects
- import/export
- audit trail when relevant
- billing only if explicitly needed

Common screens:

- dashboard
- object list
- object detail
- create/edit form
- settings/admin
- reports

## Marketplace Or Booking

Specify:

- supply-side and demand-side users
- listing model
- search/filter/sort
- availability or inventory
- booking/order lifecycle
- cancellation/refund policy if relevant
- trust and safety needs

Common screens:

- browse/search
- listing detail
- checkout/booking
- provider dashboard
- order/booking status

## Learning Or Tutor Product

Specify:

- learner profile
- curriculum or skill map
- assessment method
- adaptive logic
- feedback style
- progress tracking
- parent/teacher view if relevant
- age-appropriate safety constraints

Common screens:

- lesson
- practice
- quiz
- progress
- review
- settings

## Dashboard Or Data Tool

Specify:

- data sources
- refresh behavior
- filters
- metrics and definitions
- chart/table interactions
- export needs
- empty/error states for missing data

Common screens:

- overview dashboard
- drilldown view
- data table
- import/connect source
- settings

## Game Or Simulation

Specify:

- genre
- core loop
- win/loss state
- controls
- entities
- physics or rules
- progression
- scoring
- pause/restart
- asset needs

Common surfaces:

- main menu
- gameplay
- HUD
- pause
- game over
- settings

## Automation Or Agent Workflow

Specify:

- trigger
- inputs
- tools/services
- decision logic
- approval points
- retry behavior
- logs
- notification behavior
- failure recovery

Common screens:

- setup
- run status
- logs/history
- approval queue
- settings

## Content Or Community Product

Specify:

- content types
- authoring flow
- moderation rules
- discovery/search
- comments/reactions
- user profiles
- reporting/blocking if public

Common screens:

- feed
- content detail
- create/edit
- profile
- moderation/admin
