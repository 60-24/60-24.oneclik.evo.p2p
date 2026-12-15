# P2P 60-24 OneClick Evo — AI Agent Instructions

## Source of Truth
The Git repository is the authoritative technical source of truth. If conversation memory conflicts with repository content, repository content wins. Read docs/knowledge/README.md and docs/knowledge/WORK_PROTOCOL.md for the project knowledge and collaboration contract.

## Working Principle
Human defines intent and approves constitutional/architectural decisions. AI analyses, proposes, implements and verifies within defined autonomy boundaries. System suggests. Human decides.

## Decision Hierarchy
1. REUSE — find an existing solution.
2. INTEGRATE — connect existing components.
3. IMPROVE — modify an existing component when necessary.
4. INVENT — create a new concept only when justified.
5. REJECT / ESCALATE — stop when constraints conflict or evidence is insufficient.

## Autonomy Zones
- GREEN: bounded implementation, tests, documentation and safe fixes within approved design.
- YELLOW: API, protocol, data-model or cross-layer changes; prepare a proposal and request human approval.
- RED: Constitution, foundational ontology, Trust model, fundamental security/governance rules; human decision required.
- BLACK: contradiction, invariant violation, unsafe or unknown state; STOP and report.

## Required Workflow
1. Read this file, START_HERE.md, docs/CURRENT_STATE.md and relevant Constitution, ontology and architecture documents.
2. Read docs/knowledge/WORK_PROTOCOL.md; check lessons and existing decisions before work.
3. Confirm repository, branch, base SHA, task ID, owner and allowed/forbidden paths.
4. Classify the task: REAL_GAP / FEATURE / TODO / OPINION / DUPLICATE / UNKNOWN.
5. Check autonomy zone and state a concise plan before non-trivial changes.
6. Implement the smallest coherent change; do not broaden scope.
7. Add/update tests; prove RED only when a real defect exists.
8. Run applicable validation and record exact command, environment and result.
9. Report commit/PR, evidence, limitations, risks and next owner.
10. Update lessons/instructions only when reusable learning is supported by evidence.

## Small Contracts
Every non-trivial task needs one observable goal, one accountable owner, source, baseline SHA, bounded scope, acceptance criteria, tests, evidence and stop conditions. Use the work-packet template in docs/knowledge/WORK_PROTOCOL.md.

## Evidence Protocol
Every significant decision identifies decision, source, reason, impact and verification. CI success proves only the checks executed for the tested commit/environment. Do not equate one platform or test path with another. Do not claim PASS/GREEN without evidence.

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
- store secrets in the repository;
- treat proposals/history as approved architecture;
- duplicate an existing test, workflow, issue or document without checking first;
- merge, push to main, rewrite history, change protected workflows or expand permissions without explicit human authorization.

## Completion
OPEN is not DONE. A task is complete only when its acceptance criteria, verification evidence and handoff are present. If there is no real GAP, report NO GAP and stop.
