# Project Knowledge Ontology — P2P 60-24

**Status:** documentation vocabulary v0.1; not a replacement for approved project ontology or Constitution.

## Boundary
This defines knowledge/documentation entities only. It does not redefine runtime entities, Trust semantics, identity or constitutional concepts.

## Entity types
| Entity | Meaning | Key fields |
|---|---|---|
| Project | Bounded P2P repository/product | repository URL, project ID |
| Goal | Intended outcome | stable ID, statement, status |
| Requirement | Testable obligation | ID, source, acceptance |
| Invariant | Condition that must remain true | ID, authority, verification |
| Concept | Defined domain term | canonical term, definition, source |
| Decision | Authorized choice | ID, status, authority, rationale |
| Component | Implemented/planned part | name, state, code/doc path |
| Contract | Observable boundary | inputs, outputs, invariants, errors |
| WorkItem | Bounded task | ID, owner, scope, status |
| Test | Executable verification | path, command, expected result |
| Evidence | Observation supporting a claim | URI/path, commit, environment, result |
| Risk | Potential adverse outcome | description, mitigation |
| Lesson | Reusable prevention knowledge | ID, evidence, prevention |
| AgentRole | Responsibility and permission boundary | role, allowed actions |
| Session | Work period/checkpoint | ID, outcome, handoff |
| Release | Published version/artifact | version, commit, release evidence |

## Relations
Project HAS_GOAL Goal; Goal REQUIRES Requirement; Requirement PROTECTED_BY Invariant; Decision GOVERNS Component/Contract; Component IMPLEMENTS Requirement; Component EXPOSES Contract; WorkItem ADDRESSES Requirement/Risk/Lesson; Test VERIFIES Requirement/Contract/Invariant; Evidence SUPPORTS Claim/Test/Decision; Lesson DERIVED_FROM Evidence; Lesson PREVENTS Risk; AgentRole OWNS WorkItem; Session RECORDS WorkItem/Decision/Evidence; Release BUILT_FROM Commit.

Relations must be explicit and sourceable. Folder proximity is not a semantic relation.

## Status vocabulary

Status values are scoped by entity type; do not treat every value as one interchangeable task status.

**WorkItem lifecycle** (the single canonical operational status vocabulary):
- **OPEN:** accepted/recorded; work has not started.
- **IN PROGRESS:** work has started and is active.
- **BLOCKED:** work cannot safely proceed; blocker and required decision are recorded.
- **IN REVIEW:** implementation is submitted and awaiting review or acceptance.
- **VERIFIED:** acceptance checks passed and verification scope/evidence are recorded.
- **DONE:** authorized outcome accepted, required verification complete, and handoff recorded.

OPEN is not DONE. IN REVIEW is not VERIFIED. A commit or green CI alone does not establish DONE.

**Decision / proposal lifecycle**:
- PROPOSED
- APPROVED
- REJECTED
- DEFERRED
- SUPERSEDED

APPROVED requires the proper human authority. UNKNOWN means the state is not established and must never be inferred. VERIFIED describes evidence quality, not approval authority; DONE describes completion of a WorkItem, not approval of a Decision.

## Machine-readable record
~~~yaml
id: REQ-001
type: Requirement
title: short-stable-label
statement: one-unambiguous-assertion
status: PROPOSED
authority: path-or-decision-id
source: [path/to/source]
relations:
  - predicate: VERIFIED_BY
    target: TEST-001
acceptance: [observable-condition]
evidence: []
owner: human-or-role
updated: YYYY-MM-DD
~~~

Use Markdown as human-readable source. Add YAML/JSON only for a real machine consumer and validate against a declared schema. Preserve stable IDs and commit provenance. For P2P domain semantics, consult approved Constitution, ontology and architecture artifacts.
