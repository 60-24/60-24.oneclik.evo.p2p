# P2P 60-24 OneClick Evo — AI Agent Instructions

## Source of Truth
The Git repository is the authoritative technical source of truth. If conversation memory conflicts with repository content, repository content wins.

## Working Principle
Human defines intent and approves constitutional/architectural decisions. AI analyses, proposes, implements and verifies within defined autonomy boundaries.

## Decision Hierarchy
1. REUSE — find an existing solution.
2. INTEGRATE — connect existing components.
3. IMPROVE — modify an existing component when necessary.
4. INVENT — create a new concept only when justified.
5. REJECT / ESCALATE — stop when constraints conflict or evidence is insufficient.

## Autonomy Zones
- GREEN: implementation, tests, documentation, refactoring and safe fixes.
- YELLOW: API, protocol, data-model or cross-layer changes; prepare a proposal and request human approval.
- RED: Constitution, ontology foundations, Trust model, fundamental security/governance rules; human decision required.
- BLACK: detected contradiction, invariant violation, unsafe or unknown state; STOP and report.

## Required Workflow
1. Read the relevant Constitution, ontology and architecture documents.
2. Check autonomy zone and frozen constraints.
3. Search for existing patterns before inventing.
4. State a concise plan before non-trivial changes.
5. Implement the smallest coherent change.
6. Add/update tests.
7. Run applicable validation.
8. Report evidence, changed files and unresolved risks.

## Evidence Protocol
Every significant decision should identify: decision, source, reason, impact and verification/evidence.

## Persistent Work Record (Required)

GitHub is the project's durable source of truth. Do not rely on local working files or chat history as the only record.

For every significant action, record the actor/provenance, date/session, starting branch and commit, objective, inspected files/PRs/issues/workflows, exact changes or read-only actions, test commands and environment, results/evidence, artifacts and hashes/URLs, limitations, decisions/approvals, and next step.

Record assistant-created prototypes even when they are only demos or mock-ups. State clearly whether source/package was committed, where it is stored, what was tested, what failed, and what remains unknown. A screenshot or chat recollection is not proof of working implementation.

Before creating a new prototype or repeating an experiment, inspect the work register, session records, repository history, branches, PRs and Actions artifacts. Prefer REUSE → INTEGRATE → IMPROVE; INVENT only after confirming a real GAP.

Use explicit evidence labels: VERIFIED IN REPOSITORY, REPORTED IN PRIOR SESSION, USER CONFIRMED, and UNKNOWN / NOT RECOVERED. Never upgrade a reported result to verified without re-running or inspecting its primary evidence.

Durable record locations:
- `sessions/SES-*/` for session-specific work, tests, checkpoints and closeouts;
- `docs/history/ASSISTANT_CREATED_PROTOTYPES_AND_WORK_LOG.md` for prototype provenance and cross-session work traceability.

Do not store secrets, private keys, API tokens or private conversation content in GitHub.

## Do Not
- introduce financial tokens or wallets;
- turn Trust Infrastructure into a payment or rating system;
- create opaque global person scores;
- silently change constitutional or ontological assumptions;
- store secrets in the repository.
