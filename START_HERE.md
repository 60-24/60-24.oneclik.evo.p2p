# P2P 60-24 OneClick Evo Positiv — START HERE

## What this repository is
A small, standalone P2P runtime proving direct Node A ↔ Node B communication.

Current proven chain:
local identity → HELLO/WELCOME/AUTH → authenticated peer → message → response

The repository is not a production P2P network and is not the complete System Builder.

## Current checkpoint
- Branch: main (this is the documented baseline; verify the active branch before work).
- Latest closed technical session: SES-085 = STONE; SES-087 documentation/audit is in progress.
- Current focus: preserve a small, modular Mini Node and find the next real GAP by inspection.
- Rule: INSPECT → UNDERSTAND → REAL GAP → RED → MINIMAL CHANGE → GREEN → EVIDENCE → STONE.

## Read in this order
1. [README](README.md) — current runtime and use.
2. [Project Knowledge](docs/knowledge/README.md) — lessons, work protocol and ontology.
3. [Current State](docs/CURRENT_STATE.md) — what is implemented and proven.
4. [Repository Map](docs/REPOSITORY_MAP.md) — code, tests, architecture and evidence.
5. [Project Overview](docs/PROJECT_OVERVIEW_FOR_HUMANS.md) — history and rationale.
6. [AGENTS.md](AGENTS.md) — mandatory human/AI engineering rules.
7. [Engineering Constitution](P2P_60-24_ENGINEERING_CONSTITUTION_v1.0.md) — authority and autonomy boundaries.
8. [Latest technical session](sessions/SES-085/SES-085_CLOSEOUT.md) — latest completed engineering change.
9. [SES-087 audit checkpoint](sessions/SES-087/SES-087_AUDIT_CHECKPOINT_04.md) — architecture authority and evidence audit.

## What is real today
Proven in repository/CI evidence:
- TCP Node A ↔ Node B communication.
- HELLO/WELCOME/AUTH handshake.
- Ed25519 proof of possession.
- NodeID derived from public key.
- Persistent local identity.
- Frame-size limit and malformed/truncated/coalesced-frame handling.
- Linux and Windows executable builds.
- Android APK build.
- Android ↔ native Windows USB/ADB integration path.
- GitHub Actions evidence and artifacts.
- Transport adapter boundary introduced in SES-081.
- SES-085 regression test for EOF after authenticated handshake.

## What is deliberately not here yet
No current GAP authorizes automatic discovery, NAT traversal, relay infrastructure, mesh, CRDT/OrbitDB, IPFS/Helia, libp2p, Trust/RealBond layers, AI/swarm orchestration, production security/GUI/installer. These remain future candidates, not current implementation requirements.

## Important boundary
P2P 60-24 is a concrete system. System Builder is a separate, broader metasystem concept. Historical System Builder material remains for traceability and must not be mistaken for the current P2P runtime.

## Engineering rule
Do not create work merely because a technology or idea exists. If inspection finds no real GAP, the correct result is NO GAP / STOP.
