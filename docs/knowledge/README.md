# Project Knowledge Base — P2P 60-24

**Status:** controlled baseline v0.1. Scope: the concrete P2P runtime and its engineering process. System Builder remains a separate repository and metasystem.

## Start here
1. [Human project overview](../PROJECT_OVERVIEW_FOR_HUMANS.md)
2. [Current implementation state](../CURRENT_STATE.md)
3. [Architecture authority index](../ARCHITECTURE_AUTHORITY_INDEX.md)
4. [Work protocol](WORK_PROTOCOL.md)
5. [Lessons learned](LESSONS_LEARNED.md)
6. [Knowledge ontology](ONTOLOGY.md)
7. [Agent instructions](../../AGENTS.md)

## Knowledge authority
| Knowledge | Canonical home | Rule |
|---|---|---|
| Goal/current behavior | README, START_HERE, CURRENT_STATE | Verify against code and tests |
| Constitution/invariants | constitution and approved governance | Highest project authority |
| Ontology/architecture | ontology, architecture, approved decisions | Only approved artifacts are normative |
| Contracts/tests | specifications and tests | Define observable behavior |
| Decisions | ADR/DEC artifacts | Follow declared authority/status |
| Lessons | This knowledge directory | Process improvement, not architecture approval |
| Work/evidence | Issues, PRs, sessions, CI | Scoped to exact task/commit/environment |

## Evidence rules
- PROPOSED is not APPROVED.
- IMPLEMENTED is not VERIFIED.
- CI GREEN proves only checks run for the identified commit/environment.
- An artifact is not automatically a release.
- OPEN is not DONE; BLOCKED is not FAILED.
- Unknown facts remain UNKNOWN.
- Completion claims link to reproducible evidence.

## Knowledge update cycle
Capture source → separate fact/interpretation/hypothesis → check existing rules → make the smallest preventive update → validate links and claims → record status/evidence.

> **Maksymalizacja przez minimalizację. Małe kroki. Małe kontrakty.**

Choose the smallest coherent change that creates a verifiable improvement.