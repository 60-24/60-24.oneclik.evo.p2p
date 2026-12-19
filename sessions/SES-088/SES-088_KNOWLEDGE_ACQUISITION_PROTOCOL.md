# SES-088 — Cross-Model Knowledge Acquisition Protocol

**Date:** 2026-12-19  
**Status:** DOCUMENTATION RECORD — PROPOSED PROCESS  
**Repository:** `60-24/60-24.oneclik.evo.p2p`  
**Branch:** `docs/knowledge-acquisition-2026-12-19`  
**Base commit:** `39271deb62504a16e03373275813c4363dae7c05`  
**Scope:** durable capture and analysis of knowledge gathered from multiple LLMs and other sources.

## 1. User direction

The user is gathering knowledge and information across LLM systems and asks ChatGPT to analyse it and preserve it in GitHub for later reinspection, interpretation and understanding.

This entry records the requested working process. It does not claim that ChatGPT can access private sessions or memories held by other LLM providers. The user must supply such material or make it accessible. Public research can be independently searched and checked when useful.

## 2. Existing repository contract

Before this change, the repository already contained:
- `AGENTS.md` with mandatory provenance and evidence logging;
- `docs/history/ASSISTANT_CREATED_PROTOTYPES_AND_WORK_LOG.md` as the durable cross-session work register;
- explicit status labels distinguishing repository-verified, prior-session-reported, user-confirmed and unknown information.

This session extends the existing work register rather than creating a competing history system.

## 3. Analysis contract

Every material knowledge item must retain source identity, author/model, date, original context, references, claims, assumptions, evidence, limitations and relationships to project material.

Analysis must distinguish:
- what the source actually says;
- what an LLM claims;
- what external research supports;
- what has been reproduced;
- what is verified in a specific repository revision;
- what the user confirmed;
- what is an inference or hypothesis;
- what conflicts or remains unknown;
- what has become an authorized project decision.

Model agreement or confidence is not proof. Original terminology and source framing must be preserved before normalization or synthesis.

## 4. Processing cycle

`CAPTURE → EXTRACT → CLASSIFY → COMPARE → GAP/CONFLICT → VERIFY → INTERPRET → INDEX → SYNTHESIZE → REVISIT`

A synthesis must retain links to source records and disclose unresolved contradictions. It must not overwrite source material or silently upgrade proposals into decisions.

## 5. Relationship to the two project tracks

- **TOR A:** build and maintain a retrievable body of source knowledge, ontology, decisions, conflicts, lessons and periodic syntheses.
- **TOR B:** use that understanding to guide bounded P2P and System Builder demos; return test results, failures and limitations as new evidence.

The two repositories remain separate. Cross-references are allowed; forced integration is not.

## 6. Authority and limits

- Existing Constitution, Statute and Manifest remain foundational; this session does not recreate or replace them.
- Human approval boundaries and the project authority hierarchy remain unchanged.
- No code, runtime, protocol, canonical ontology, Trust model or workflow is changed.
- No secrets, private keys, API tokens or private conversation content are to be committed.
- Copyright and source-sharing restrictions must be respected.
- No periodic cadence is declared approved by this record.

## 7. Actions performed

1. Read `AGENTS.md`, `README.md`, `START_HERE.md`, `docs/CURRENT_STATE.md`, `P2P_60-24_ENGINEERING_CONSTITUTION_v1.0.md`, the existing work register and SES-087 checkpoint from GitHub.
2. Confirmed the repository's existing durable-record requirement and authority boundaries.
3. Created documentation branch `docs/knowledge-acquisition-2026-12-19` from base commit `39271deb62504a16e03373275813c4363dae7c05`.
4. Appended the cross-model knowledge acquisition protocol to the existing work register.
5. Created this session record.

## 8. Verification and limits

- GitHub read operations succeeded for the listed files.
- This is a documentation-only change; no test suite or runtime validation is applicable.
- No external LLM session or private memory was accessed.
- No new research claim was introduced or independently verified.
- System Builder repository has not yet been updated by this session.
- The branch has not been merged into `main`; no PR is created by this record.

## 9. Next action

When the user supplies the next batch of model outputs or documents, capture each source with provenance, classify claims, compare against existing project knowledge and evidence, and add traceable records without overwriting original material.


## 10. Independent review and correction — 2026-12-19

**Reviewer/source:** Claude review supplied by the user in ChatGPT.  
**Status:** REVIEW FINDINGS RECORDED; this document remains a proposal and is not an approved canonical process.

### Findings accepted

1. **Existing knowledge-governance work was not inspected deeply enough before this branch was created.** PR #41 already proposes a P2P knowledge base with docs/knowledge/README.md, WORK_PROTOCOL.md, LESSONS_LEARNED.md and ONTOLOGY.md, plus updates to AGENTS.md, START_HERE.md and README.md. This substantially overlaps the purpose of this document. PR #41 must be treated as the primary existing candidate for consolidation/review, not duplicated by this branch.
2. **The status vocabulary added here is not suitable as a second canonical vocabulary.** Main-branch AGENTS.md already defines VERIFIED IN REPOSITORY, REPORTED IN PRIOR SESSION, USER CONFIRMED, and UNKNOWN / NOT RECOVERED. PR #41's ontology defines WorkItem lifecycle and proposal/decision lifecycle separately. Any future source-knowledge classification must reuse or explicitly extend the existing model, not create parallel synonymous labels.
3. **The ten-step processing cycle is a proposal, not an approved replacement for the existing work protocol.** PR #41 already defines a knowledge update cycle and evidence-led work cycle. Map any additional steps to those mechanisms before proposing a change.
4. **Public-repository privacy boundary needs to be explicit.** Do not commit private LLM transcripts, private conversations, credentials, personal secrets or material not authorized for public release. Public records may contain source metadata, public URLs, non-sensitive hashes, sanitized analysis and user-approved excerpts only. Raw/private source material requires a separately approved private storage location.
5. **Session-number collision exists.** PR #14 already contains several sessions/SES-088/ files and is titled SES-088; PR #17 already contains SES-089 material. This new file's path and label must not be interpreted as a valid unique session assignment. It is a draft knowledge-protocol note only, not an official SES-088 session.
6. **Two-track labels are unresolved.** The current user direction clearly establishes two concurrent kinds of work: (a) knowledge/documentation recovery and synthesis, and (b) simple P2P and System Builder demos. However, the letter labels TOR A / TOR B were not explicitly supplied in the 19 December instruction. The November master plan defines two strategic goals (A = P2P product, B = System Builder product), which are not the same as the current two workstreams. Until the earlier 10 December source is located and reconciled, use descriptive names and do not assign A/B labels.
7. **The short seven-stage phrase in the prior ChatGPT response is a summary, not a second workflow.** It is non-canonical and should not be used as an alternative to the existing repository workflow.

### Independent repository facts checked

- Current main at this inspection: 39271deb62504a16e03373275813c4363dae7c05.
- This branch is two commits ahead of that main and has no PR created by this work.
- The two branch commits were verified by GitHub API:
  - c3e48d984c2daa6044522dd2ab22cb71b61086a3 — work-register addition.
  - 92b77ff45b3d9a52f2290e619974bf9df578bf9b — this protocol file.
- PR #41 is open and draft, with head bc815e1915bc272c64edc17da8b786ead8862fbd, based on 9410b745. Compared with current main, it is 14 commits ahead and 3 behind; it requires reconciliation before any merge.
- PR #41's description reports 11/12 checks succeeded on its latest stated head and an Android plugin-resolution failure on the first attempt, with a retry then in progress. This is the PR description's reported status, not a fresh CI verification in this review.
- The repository currently has 15 open PRs. No new PR has been opened for this branch.
- PR #14 already occupies the SES-088 session namespace; PR #17 occupies SES-089. This file must not claim either identifier as a unique session.

### Corrected disposition

- Keep this branch as a non-canonical review artifact for now.
- Do not merge it or create a PR.
- Do not treat its status labels or ten-step cycle as approved.
- Do not create a second knowledge base alongside PR #41.
- Before any future documentation mutation, reconcile PR #41 with current main, inspect existing work protocol/ontology/evidence mechanisms, and decide the private-source storage boundary.
- Keep the two current workstreams described by purpose, without A/B labels, until historical evidence resolves the naming conflict.

This review corrects the earlier ChatGPT statement that implied the new protocol had become the working standard. No user approval of that status is recorded.
