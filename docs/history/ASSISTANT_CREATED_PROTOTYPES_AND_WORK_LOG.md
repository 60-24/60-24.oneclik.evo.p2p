# Assistant-Created Prototypes and Work Register

**Created:** 2026-12-14  
**Purpose:** prevent repeated work and preserve the provenance, scope, implementation state, tests, failures, and limitations of prototypes and engineering work created by ChatGPT/AI collaborators.

> This register is an evidence index, not a claim that every historical artifact is recoverable. Unknown details remain explicitly unknown. Repository code, commits, tests, CI and artifacts take precedence over chat recollection.

## 1. Operating rule — GitHub is the project record

The user has clarified that there are no local project working files available to rely on; the GitHub repository is the project source of truth.

From this point, every significant project action must be recorded in GitHub:
- inspection and audit scope;
- prototype/design creation and its provenance;
- files/artifacts created and where they were stored;
- commands, environments and test results;
- failures, defects, limitations and unverified claims;
- decisions, approvals, rejected alternatives and reasons;
- handoff state and exact next action.

A chat response or an ephemeral downloadable file is not a durable project record. Before creating a new prototype, search this register, session records, repository history, branches, PRs and artifacts. Reuse or repair existing work where justified; do not recreate it merely because its previous session ended.

For each record distinguish:
- **VERIFIED IN REPOSITORY** — code/document/commit/test/CI artifact was directly inspected;
- **REPORTED IN PRIOR SESSION** — recorded in conversation history, not independently re-run here;
- **USER CONFIRMED** — explicitly clarified by the user;
- **UNKNOWN / NOT RECOVERED** — evidence is not currently available.

Do not write secrets, private conversation content, API keys or private identity material into the repository.

## 2. Prototype record — earlier MicroKernel / UDP 6024 interface

**Provenance:** user confirms that this prototype was created by ChatGPT/assistant in earlier work.  
**User's assessment:** it existed before the current AI Bridge work, but did not operate correctly.  
**Repository status at this audit:** no matching source artifact was located by searches for `MikroKernel`, `P2P-MK` or `6024` as a prototype name. This is not proof that no historical code ever existed; it means the specific assistant-created UI/prototype source has not yet been identified in the current repository inspection.

### What is visible in the screenshot supplied in the conversation

- MicroKernel v0.1 / P2P-MK v0 labels;
- UDP communication, port 6024;
- node identity fingerprint and manual fingerprint comparison;
- node discovery/search and connection by IP address;
- message sending to connected nodes;
- rejected-frame indication;
- visible warning/statement that message content was not encrypted and that signatures were intended to protect authenticity.

These are **visible UI/concept details**, not proof that the underlying transport, discovery, handshake, identity verification or two-way messaging worked.

### Missing evidence — must not be invented

Not yet recovered:
- exact source files and source revision;
- exact artifact/package name and storage location;
- exact assistant session/date that produced this specific screenshot prototype;
- whether the screenshot corresponds to Android code, a browser mock-up, or another executable;
- actual test commands, device/OS versions and network topology;
- exact observed failure symptoms and root causes;
- whether any component can be safely reused.

### Required next investigation

1. Search the repository history, old session records, branches, PRs, Actions artifacts and available conversation artifacts for the exact prototype.
2. Identify source revision and separate UI mock-up from executable transport implementation.
3. Reconstruct the observed failures from tests/logs or ask the user one focused question if evidence is insufficient.
4. Record each failure as symptom → reproduction → root cause (confirmed or hypothesis) → evidence → lesson → impact on current architecture.
5. Do not rebuild or reuse this prototype until its status and failure boundary are understood.

## 3. Related repository history — Microkernel genealogy

The repository already contains historical engineering records relevant to the broader Microkernel concept:

- `sessions/SES-046/SES-046_MICROKERNEL_GENEALOGY.md` — terminology boundary and handshake work. It explicitly treats historical Microkernel definitions as evidence, not automatically frozen architecture.
- `sessions/SES-048/SES-048_SESSION_BOOTSTRAP.md` — says the Microkernel v0.1 specification is directional material, not proof of implementation, and prohibits implementing it wholesale without a real GAP.
- `sessions/SES-055/SES-055_CLOSEOUT.md` — records a verified identity-observability correction and Linux artifact evidence.

These documents are useful context but do **not** by themselves identify the exact assistant-created UDP 6024 screenshot prototype or explain why it failed.

## 4. Related assistant-created deliverable — P2P60-24-Demo.zip

**Prior-session report date:** 2026-12-08.  
**Reported provenance:** a presentation/demo package assembled by the assistant using P2P code copied from the PR #37 tip (V2, not merged at that time).  
**Reported package:** `P2P60-24-Demo.zip`.  
**Reported launchers:** `start.cmd`, `start.sh`, and README; `start.cmd` was intended to open a browser panel.

### Reported verification (not independently re-run in this repository audit)

- Linux self-test: 18/18;
- browser UI console: no errors observed;
- Windows execution: not verified;
- network restrictions prevented completing the Windows setup test;
- package was not reported as merged or committed to the P2P repository.

This package must be treated as a separate deliverable from the earlier UDP 6024 MicroKernel screenshot unless evidence proves they are the same artifact. Do not assume they are identical.

### Required next investigation

Locate the exact ZIP in conversation attachments/artifacts or the user's file library if available. If recovered, inspect its contents and document:
- file manifest and hashes;
- source commit(s) copied;
- differences from the repository;
- launch procedure;
- actual tests and platforms verified;
- known defects;
- whether it remains useful or is superseded.

Do not claim the ZIP is currently available merely because a prior session reported it.

## 5. Current repository boundary — correction to stale conversation assumptions

During this audit, the current default-branch README and current-state documentation were fetched from GitHub. They describe a more developed runtime than some earlier conversation summaries:

- TCP transport with HELLO/WELCOME/AUTH;
- Ed25519 cryptographic identity and proof-of-possession;
- NodeID derived from the public key;
- persistent local CLI identity;
- frame-size protection and malformed/truncated/coalesced-frame handling;
- transport adapter boundary with TCP implementation;
- Linux and Windows executable builds and Android APK build;
- Android ↔ native Windows ADB integration path.

The fetched README also documents that the current program logs the received message on the receiving node's console. Therefore a blanket claim that current runtime message content is never logged would be false.

**Important:** previous chat summaries that described the current `main` runtime as plaintext/unsigned or gave older transport details must be revalidated against current repository code and current CI before reuse. Repository HEAD may have moved since any historical SHA cited in chat.

## 6. Required session logging template

Every substantial action should add a concise entry to the appropriate session record or this register:

| Field | Required information |
|---|---|
| Date/session | UTC date and session identifier |
| Actor/provenance | ChatGPT, Claude, Copilot, human, script, external tool |
| Goal | Exact bounded objective |
| Starting state | Repository, branch, commit SHA |
| Inspection | Files, PRs, issues, workflows, artifacts inspected |
| Action | Exact files/commands/API actions; read-only vs mutation |
| Test | Command, environment, test scope |
| Result | Exact PASS/FAIL/BLOCKED and output/evidence |
| Artifact | Repository path, commit, Actions run/artifact, hash or URL |
| Limitations | What was not tested or could not be verified |
| Decision | Accepted/rejected/proposed and approver |
| Next step | One precise next action |

Never infer a test result from a code review. Never use a local-only artifact as if it were in GitHub. When an artifact is important, preserve its source or a durable manifest, provenance, hash and test report in the repository, subject to security and size constraints.

## 7. Immediate open items

1. **OPEN:** recover the exact assistant-created UDP 6024 prototype source/artifact.
2. **OPEN:** establish what specifically failed in that prototype.
3. **OPEN:** recover and inspect `P2P60-24-Demo.zip` and determine whether it is distinct from the UDP prototype.
4. **OPEN:** reconcile all AI Bridge assumptions against current `main`, not stale chat summaries.
5. **OPEN:** continue AI Bridge v3 only after the above historical analysis and the v2 contract corrections are documented.

## 8. Provenance and status summary

| Item | Provenance | Current evidence status | Repository status |
|---|---|---|---|
| UDP 6024 / MicroKernel UI prototype | Assistant-created; user-confirmed | Screenshot details visible; source and failure cause not recovered | Specific artifact not located |
| Microkernel genealogy and handshake history | Repository session records | Directly fetched from GitHub | Present in repository |
| `P2P60-24-Demo.zip` | Assistant-created, reported 2026-12-08 | Prior report says Linux 18/18; not re-run | Not confirmed in repository |
| Current TCP/Ed25519 runtime | Repository README/current-state docs | Directly fetched; code and live CI still require targeted reinspection | Present in repository |

**Rule:** unknown means unknown. Preserve it as an open item rather than filling the gap with a plausible story.


## 9. Knowledge acquisition across AI models — 2026-12-19

**Status:** PROCESS PROPOSED / DOCUMENTATION-ONLY RECORD  
**Initiated by:** user direction in ChatGPT session, 2026-12-19  
**Purpose:** preserve external and cross-model knowledge for later review, interpretation, synthesis and evidence-based project decisions.

The user is gathering knowledge and information from multiple LLM systems. ChatGPT is tasked with analysing material made available to it, preserving provenance and recording useful results in GitHub for later reinspection and understanding.

### Scope and access boundary

- Potential sources include ChatGPT, Claude, Gemini, Copilot and other LLMs, plus documents, code, experiments, research and human observations.
- ChatGPT cannot directly inspect private sessions or private memory belonging to other LLM providers. Such material must be supplied or made accessible by the user.
- Publicly accessible research may be independently searched and checked when relevant.
- No claim is made that every LLM or source has already been searched.
- This record does not authorize access to private accounts, credentials or conversations.

### Required treatment of each incoming knowledge item

Preserve, where available:

1. Stable record ID and title.
2. Source provider/model, author or speaker.
3. Original date and date received.
4. Original file, URL, conversation/export or artifact reference.
5. Exact context and problem the source addresses.
6. Source content or a faithful extract, subject to privacy, copyright and security constraints.
7. Concepts, definitions, assumptions and proposed mechanisms.
8. Claims and their evidence, including test conditions and limitations.
9. Relations to existing P2P / System Builder concepts and documents.
10. Conflicts, duplicates, alternative interpretations and unresolved questions.
11. Analysis outcome and a traceable reason for any classification.
12. Follow-up needed to verify, reproduce or decide.

Do not silently rewrite the source into the project's terminology. Preserve original terms first; add normalized terminology separately.

### Knowledge status labels

Use explicit labels and do not collapse them:

- **SOURCE-RECORDED** — faithfully captured from an identifiable source; not necessarily true.
- **MODEL-CLAIM** — an assertion made by an LLM or author.
- **RESEARCH-SUPPORTED** — supported by identifiable external research; cite the source and date.
- **REPRODUCED** — independently reproduced under recorded conditions.
- **REPOSITORY-VERIFIED** — confirmed in a specified repository revision or artifact.
- **USER-CONFIRMED** — explicitly confirmed by the user.
- **PROJECT-DECISION** — formally accepted by the authorized human decision-maker; record authority and date.
- **HYPOTHESIS / INFERENCE** — analysis or interpretation, not a source fact.
- **CONFLICTED** — materially inconsistent sources or evidence.
- **OPEN / UNKNOWN** — not yet established.

An LLM's confidence, fluency, consensus with another model, or repeated assertion is not verification. Agreement between models may identify a useful research lead, but does not independently prove a claim.

### Analysis procedure

For each material source:

1. **CAPTURE** — preserve source identity, date and context.
2. **EXTRACT** — separate claims, concepts, assumptions, evidence and proposals.
3. **CLASSIFY** — apply the status labels above.
4. **COMPARE** — compare with existing source documents, ontology, decisions, code, tests and other model outputs.
5. **GAP / CONFLICT** — identify missing evidence, contradictions, duplication and ambiguity.
6. **VERIFY** — search authoritative sources or reproduce a claim where practical.
7. **INTERPRET** — explain implications and alternative readings without altering the source.
8. **INDEX** — add cross-references so the material can be found and reconsidered.
9. **SYNTHESIZE** — update project-wide understanding only when supported; preserve links to source records.
10. **REVISIT** — keep unresolved items available for future review when new evidence appears.

### Two-track integration

This knowledge process supports the user's two parallel work tracks:

- **TOR A — documentation and understanding:** source archive, ontology, knowledge index, decisions, contradictions, lessons and periodic syntheses.
- **TOR B — P2P and System Builder demos:** use documented knowledge to shape bounded experiments; return observed results, test evidence and failures to the knowledge record.

Demo outcomes must not be retroactively presented as proof of broad architectural claims. Each result applies only to its tested revision, environment and scope.

### Authority and safety

- Existing project authority hierarchy and human approval boundaries remain unchanged.
- Constitution, Statute and Manifest are existing foundational documents; this process does not recreate or supersede them.
- No AI-generated synthesis can approve constitutional, ontological, Trust or governance changes.
- P2P and System Builder remain separate repositories and systems; cross-references are allowed, forced integration is not.
- Do not commit secrets, private keys, API tokens, personal private conversations or material the user is not entitled to share.
- Respect copyright: store concise extracts and metadata where full source redistribution is not permitted; link to the original.
- Keep source records immutable where practical. Corrections and reinterpretations should be additive and dated, with a clear link to the earlier record.

### Periodic review

No fixed cadence is approved by this entry. Review should occur at meaningful milestones or when a sufficient body of new material has accumulated. Each synthesis must identify its source set, cut-off date, unresolved conflicts and what changed since the previous synthesis.

### Initial status

- **USER-CONFIRMED:** user intends to gather knowledge across multiple LLMs and wants ChatGPT to analyse and preserve it for later reinspection and interpretation.
- **REPOSITORY-VERIFIED:** existing P2P `AGENTS.md` requires durable provenance/evidence records; the existing work register is the established location for cross-session traceability.
- **OPEN:** define a stable source-record location and index after inspecting existing documentation conventions; do not create duplicate registers.
- **OPEN:** establish the corresponding knowledge-record convention in the separate System Builder repository.
- **OPEN:** collect and classify the next batch of source material. No external LLM source has been newly imported or verified by this entry.

**Change boundary:** documentation only. No runtime, protocol, ontology, Trust model, workflow or canonical project decision is changed.
