# Human + AI Work Protocol — P2P 60-24

**Status:** operational baseline v0.1. Subordinate to the P2P Engineering Constitution, approved project-level authority, approved ontology, approved architecture decisions and AGENTS.md.

## Motto
**Maksymalizacja przez minimalizację — małymi krokami, małymi kontraktami.**

## Mandatory start
1. Confirm repository, branch, base commit and task ID.
2. Read AGENTS.md, START_HERE.md, CURRENT_STATE.md, `P2P_60-24_ENGINEERING_CONSTITUTION_v1.0.md` and relevant authoritative designs.
3. Inspect existing code, tests, issues, PRs and workflows before proposing anything new.
4. Classify: REAL_GAP, FEATURE, TODO, OPINION, DUPLICATE or UNKNOWN.
5. Check autonomy zone GREEN / YELLOW / RED / BLACK.
6. State plan, allowed/forbidden paths, evidence and stop conditions.

## Small Work Contract
Every non-trivial task defines:
- ID and one accountable owner;
- one observable goal;
- source issue/session/decision and baseline branch + commit SHA;
- allowed and forbidden paths;
- inputs, outputs, invariants and acceptance criteria;
- tests and expected results;
- commands, environment, commit and CI evidence;
- stop conditions and handoff.

~~~yaml
work_packet:
  id: P2P-XXX
  owner: human-or-agent
  status: OPEN
  goal: one observable result
  source: [issue/session/decision]
  baseline: {branch: feature/name, commit: "<sha>"}
  scope: {allowed: [], forbidden: [main, merge, protocol-redesign]}
  acceptance: []
  verification: {command: "...", expected: "..."}
  evidence: []
  stop_if: [scope-expands, authority-unclear, evidence-unavailable]
~~~

## Execution cycle
INSPECT → UNDERSTAND → GAP → FAIL → IMPLEMENT → PASS → EVIDENCE → STONE.

FAIL must occur for the intended defect; never manufacture a failure. GREEN / YELLOW / RED / BLACK refer only to autonomy zones. If no real GAP exists, stop. For documentation-only work, validate claims, links, authority labels and consistency instead of inventing a code test.

## Autonomy and boundaries
These autonomy-zone definitions are governed by `P2P_60-24_ENGINEERING_CONSTITUTION_v1.0.md`. They are P2P-specific and are not inherited from System Builder.\n\n- GREEN: bounded tests, documentation, non-contract refactors and safe fixes within approved design.
- YELLOW: API, protocol, data model, cross-layer contract, dependencies or externally visible behavior — proposal and human approval before implementation.
- RED: Constitution, foundational ontology, Trust model, fundamental security/governance and project direction — human decision required.
- BLACK: contradiction, invariant violation, unsafe/unknown state or insufficient authority — STOP.

Never merge, push to main, rewrite history, change protected workflows or expand permissions without explicit approval from an authorized human, recorded in the relevant Issue/PR. An agent acting as Coordinator cannot grant this approval. Use a task branch and PR.

## Team collaboration
One task = one owner. Specialists provide independent reviews or separate deliverables. Parallel work only on disjoint files/contracts or with explicit coordination. Share one packet, vocabulary and evidence format. Unresolved conflicts go to the human. Agent output is a proposal until checked against repository state.

## Reporting
Use the WorkItem lifecycle defined once in [Project Knowledge Ontology](ONTOLOGY.md). OPEN is not DONE. IN REVIEW is not VERIFIED. A commit or green CI alone does not establish DONE.

Report changed paths and commit/PR; exact tests/commands and environment; CI run and tested SHA; missing evidence; risks and next owner. Local test is not CI. CI is not physical-device proof.

## Knowledge update
Update LESSONS_LEARNED.md only after evidence review. Improve the smallest authoritative instruction/test/index that prevents recurrence.
