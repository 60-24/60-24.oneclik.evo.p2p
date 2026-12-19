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
