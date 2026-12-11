# Lessons Learned — P2P 60-24

**Status:** living register v0.1. This is a prevention system, not a blame list or architecture authority.

## Entry contract
Every concrete incident must include ID, date/session, source/evidence, observed fact, root cause (if known), impact, prevention, verification and status. Suspected causes must be labeled as hypotheses. Missing evidence means NEEDS_EVIDENCE.

## Initial prevention rules
These are risk patterns grounded in existing repository governance and authority boundaries. They do not claim that a particular person or agent committed an incident.

| ID | Risk pattern | Prevention | Verification |
|---|---|---|---|
| LRN-001 | Confusing P2P runtime with System Builder | Name target repository and scope in every task; keep product and metasystem separate. | Check issue, branch and allowed paths. |
| LRN-002 | Treating proposals/history as approval | Check declared status and authority; repetition never upgrades PROPOSED to APPROVED. | Verify source artifact and authority index. |
| LRN-003 | Overstating test/CI results | Tie PASS/GREEN to exact commit, command/check, environment and output. | Inspect the actual run and tested SHA. |
| LRN-004 | Treating one platform/path as proof of another | Distinguish Linux, Windows, Android, emulator, ADB and physical LAN evidence. | Record device/OS, transport, command and result. |
| LRN-005 | Expanding scope before proving a GAP | Classify REAL_GAP / FEATURE / TODO / OPINION / DUPLICATE / UNKNOWN; if no GAP, stop. | Reproducible RED or explicit NO_GAP result. |
| LRN-006 | Duplicating tests, workflows, docs or issues | Search existing artifacts before creating new ones; extend existing source when appropriate. | Link inspected artifacts and explain necessity. |
| LRN-007 | Ambiguous/broad agent assignments | One owner, bounded work packet, allowed/forbidden paths and stop conditions. | Review diff against packet. |
| LRN-008 | Completion without durable handoff | Record changed paths, commit/PR, tests, CI evidence, risks and next owner. | New contributor can continue from repository alone. |
| LRN-009 | Mixing facts, projections and interpretations | Label observation, evidence, derived state and hypothesis separately; preserve provenance. | Link claims to source and transformation rule. |

## Incident log
No individual incident is marked verified in this initial baseline. Add incident-specific entries only after inspecting a commit, issue, PR, workflow run, test output or closeout.

| ID | Date/session | Source/evidence | Observed fact | Root cause | Prevention | Status |
|---|---|---|---|---|---|---|
| — | — | — | No verified incident entries yet | — | — | EMPTY_REGISTER |

## Learning loop
OBSERVATION → EVIDENCE → CLASSIFICATION → ROOT-CAUSE ANALYSIS → PREVENTIVE RULE → TEST/CHECK → REVIEW → UPDATE.

A reusable lesson should improve an instruction, work packet, test/CI guard, authority index or handoff. Do not duplicate existing rules.