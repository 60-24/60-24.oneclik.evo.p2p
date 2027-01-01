# Repository Continuity, Authority and Open-Work Triage

**Date:** 2027-01-01  
**Reviewer:** ChatGPT  
**Status:** NON-NORMATIVE / READ-ONLY AUDIT / NO MERGE AUTHORITY  
**Repository:** `60-24/60-24.oneclik.evo.p2p`  
**Main inspected:** `9f971211bc988b7c346b04fc0947ab20df7655fc`

## 1. Inventory snapshot

At the time of inspection:
- `main`: 458 tree items;
- 48 branches;
- 21 workflow files;
- 78 session directories on `main`;
- 16 open pull requests;
- 16 open issues (32 open GitHub items in total when PRs are included).

The latest `main` commit `9f971211bc988b7c346b04fc0947ab20df7655fc` adds only:
`docs/plans/LOCAL_AI_AND_DISTRIBUTED_COMPUTE_FUTURE_PLAN.md`.

That plan is explicitly marked FUTURE / CONCEPT ONLY / NOT APPROVED ARCHITECTURE / NOT IMPLEMENTED. It preserves optional Local AI and user-consented distributed compute as future possibilities and explicitly says not to expand the minimal kernel now.

Current main CI: 17/17 check-runs succeeded. This does not imply the open PRs are merged or that future capabilities are implemented.

## 2. Authority and source recovery

### 2.1 Current main

The following were inspected:
- `AGENTS.md`;
- `constitution/README.md`;
- `ontology/README.md`;
- `docs/ARCHITECTURE_AUTHORITY_INDEX.md`;
- `docs/CURRENT_STATE.md`;
- `docs/REPOSITORY_MAP.md`;
- `START_HERE.md` and `README.md`.

The repository explicitly says that the Project Constitution and frozen-invariant files listed in `constitution/README.md` are planned/documentary areas, not proof that the files exist. The `ontology/` directory on main contains only its README. The authority index says the canonical ontology has not yet been represented by specific ontology files in that directory.

### 2.2 Constitution draft on an unmerged branch

Branch `phase/03-project-constitution` at
`a1732235a3cd7f35c96f9d1787e01d472a96c573` contains:
- `constitution/PROJECT_CONSTITUTION.md` — version 0.1 DRAFT, CONTROLLED / NOT YET FROZEN;
- `constitution/INVARIANTS_FROZEN.md` — DRAFT / CONTROLLED;
- `constitution/AUTONOMY_ZONES.md` — controlled autonomy-zone description.

The Project Constitution draft says it is a controlled reconstruction and becomes authoritative only after human approval. It is not the approved v0.4.0 source and is not on main.

### 2.3 Older Library source

A Library file named `CONSTITUTION-v0.3.3--2025-04-30.md` was found, but its internal heading identifies v0.2.5. It contains historical RealBond language describing a mutual promissory note/weksel and PLN amounts. This is not safe to treat as current authority because later project boundaries explicitly exclude payment systems and financial guarantees.

### 2.4 Unresolved authority gap

The primary approved Project Constitution v0.4.0, Statute and Manifest have not yet been recovered as verifiable source artifacts in the inspected main tree or Library search. Their existence may be established elsewhere; this audit does not claim they do not exist.

Until their exact source, version, approval state and provenance are verified:
- do not reconstruct them from memory;
- do not treat v0.1 DRAFT or v0.2.5/v0.3.3 historical material as the current Constitution;
- do not promote historical ontology summaries into canonical ontology;
- do not approve constitutional, ontological, Trust or governance changes.

## 3. Ontology and architecture boundary

- `docs/history/02_ONTOLOGY_RECONSTRUCTION.md` on branch `docs/history-ontology-reconstruction-2026-12-21` is explicitly a historical synthesis and working glossary, not a new canonical ontology.
- It distinguishes Human/Relation/Need/Environment, OmniKernel's five historical primitives and later Microkernel concepts; it also records that terms such as OmniKernel, Microkernel, Kernel-DNA, SFO, SEE and RealBond changed scope across dates.
- `docs/knowledge/ONTOLOGY.md` proposed in PR #41 is a **documentation vocabulary** (Project, Goal, Requirement, Decision, WorkItem, Test, Evidence, etc.). It explicitly does not replace the P2P domain ontology.
- `docs/03_ARCHITECTURE_EVOLUTION.md` on the history branch is a historical reconstruction, not an implementation specification. It correctly distinguishes the dashboard prototype, older Go/UDP concepts, Microkernel proposal and current Python/TCP runtime.
- `docs/TAGOLOGY_DEFERRED.md` on main says Tagologia is PARKED / EXPERIMENTAL, not canonical, and creates no current GAP.

These distinctions are useful and should be preserved. No new ontology or architecture structure is justified by this audit.

## 4. Open PR map

### 4.1 SES-090 protocol and dependent test/CI work

| PR | Scope | Base / dependency | Evidence and current boundary |
|---|---|---|---|
| #20 | SES-090 signed, session-bound messages | main (based on older main SHA) | Draft, unmerged. Implementation commit has 13/13 check-runs; latest docs-only head has 12/12. See separate ChatGPT SES-090 review. |
| #27 | replay-across-session regression test | stacked on #20 | Test-only; local evidence recorded. No workflow changes, so this PR's own CI does not establish that the new file ran. |
| #29 | literal wire-format contract vectors | stacked on #20 | Test-only; local evidence recorded. No workflow changes, so this PR's own CI does not establish that the new file ran. |
| #34 | signed-frame size-boundary characterization | stacked on #20 | 8 local tests recorded. No workflow changes; not registered in PR #32 or #37 workflows. Its new tests remain without CI execution evidence. |
| #32 | Windows fail-fast, registration of replay/vector/cleanup tests, SES-044 repair | stacked on #20 | 12/12 check-runs. Linux/Windows workflows explicitly run #27/#29/#30 test files. |
| #30 | cleanup-safety static guard | main | 36 local tests recorded; no workflow changes. Same test file is included/registered by #32. |
| #36 | HOME/USERPROFILE isolation | main | 6 local tests recorded; no workflow changes. PR #37 carries the same files and adds CI registration. |
| #37 | home-isolation CI registration and home-leak guard | stacked on #32; includes #36 files | 12/12 check-runs. Linux/Windows workflows include the isolation test and a real-home leak guard. |
| #38 | SES-043 server-side receipt assertion and removal of fixed sleep | main | 12/12 check-runs including the separate two-node proof; Linux workflow only for SES-043. |

Important merge-graph observations:
- #27, #29 and #34 depend on #20.
- #32 also depends on #20 and contains the test files from #27, #29 and #30.
- #37 depends on #32 and includes the three files from #36; its own description says #36 becomes redundant after the stack lands.
- #34's frame-size test is not included in the #32/#37 workflow lists. This is a concrete remaining CI-registration gap if the test is intended to be a required regression test.
- Do not merge these branches in arbitrary order; review the stacked bases and duplicate/cherry-picked files first.

### 4.2 Knowledge and method documentation

| PR | Scope | Status / finding |
|---|---|---|
| #41 | knowledge index, lessons register, documentation ontology and work protocol | Draft; latest head has 12/12 check-runs. PR body still says 11/12 with a retry in progress, so its status text is stale. The new ontology is explicitly documentation-only and non-domain. Some wording refers to approved project-level authority without linking the primary approved source; reconcile that provenance before acceptance. |
| #42 | shared systems-thinking principles | Open, not draft; 12/12 check-runs. The method is explicitly non-normative and keeps P2P and System Builder independent. Its P2P note says approved Constitution, Statute and Manifest exist, but provides no source links; that assertion needs exact provenance. |
| #19 | master project plan/bootstrap | Documentation-only proposal; no runtime effect. Review for currency before acceptance. |
| #17 | P2P Client v0.1 brief and Claude work order | Documentation-only; inspection task, not implementation authorization. |
| #15 | GitHub cloud-development model | Documentation-only; not a runtime dependency. |
| #14 | runtime/workspace/dependency and AI-agent boundaries | Documentation-only; useful boundary reference, but not a runtime change. |

### 4.3 Deferred experimental work

PR #13 (Tagologia H/S) has 12/12 check-runs but `mergeable_state=dirty`. Main's `docs/TAGOLOGY_DEFERRED.md` explicitly parks it as experimental and says not to integrate without a concrete GAP. Do not treat its CI status as a reason to reopen the proposal.

## 5. Open issue map

The 16 open issues observed include:
- #22 — SES-091 design: authenticated response and server identity pinning;
- #21, #23, #35 — independent read-only reviews of PR #20;
- #24 — replay-across-session test (PR #27);
- #26 — protocol contract vectors (PR #29);
- #25 — cleanup safety (PR #30 and follow-up #36/#37);
- #31 — CI integration and Windows failure propagation (PR #32/#37);
- #33 — server-side receipt test (PR #38);
- #40 — cross-platform delivery, Android first;
- #39 — AI collaboration coordination channel;
- #28 — invitation for external AI and human contributors;
- #18 — replay protection for the separate Go minikernel example;
- #5–#7 — older external-review/discussion threads.

Issue #22 remains a separate YELLOW design concern; it should not be silently folded into SES-090. Issues and PRs remain open unless the human explicitly accepts/merges/closes them.

## 6. Findings and next actions

1. **Current main is still V1.** SES-090 V2 is a draft PR and is not part of main.
2. **The minimal runtime boundary remains intact.** The current main is Python/TCP with Ed25519 handshake and optional trusted introductions. Local AI/distributed compute is recorded only as a future plan.
3. **Project-level authority is the main knowledge gap.** Recover the approved Constitution v0.4.0, Statute and Manifest with their exact versions and approval evidence before attempting any canonical ontology or architecture reconciliation.
4. **CI evidence must be interpreted per file and workflow.** Green checks on a test-only PR do not prove a new test ran if the workflow does not invoke it. PR #34 remains the visible example.
5. **The PR graph is stacked.** #20 → #32 → #37 is a dependency chain; #27/#29/#34 are additional #20-based branches; #30/#36 overlap with #32/#37.
6. **No code implementation is justified by this inventory.** The next useful work is read-only audit of the separate System Builder repository, followed by source-backed chronology/genealogy. Keep the two repositories separate.

## 7. Actions taken in this audit

- Read-only GitHub inspection of main, branches, PRs, issues, code, workflow definitions and CI check-runs.
- Read-only Library search for primary constitutional sources and prior project material.
- Created a separate documentation branch and audit reports only.
- No change to main, src, tests, workflows, issues, PR states, repository settings or releases.
- No merge and no new PR.

**Current outcome:** INSPECT / UNDERSTAND / GAP mapping complete for the P2P repository inventory. Constitutional authority recovery remains OPEN. Protocol and CI PR decisions remain with the human.
