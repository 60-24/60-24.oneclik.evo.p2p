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
