# P2P Demo — baseline and next evidence gap

**Date:** 2026-12-22  
**Status:** INSPECT / UNDERSTAND — documentation work, no runtime changes  
**Repository:** 60-24/60-24.oneclik.evo.p2p  
**Baseline reference:** main commit 39271deb62504a16e03373275813c4363dae7c05 (latest commit returned by the connected GitHub commit search in this audit).

## 1. What exists

The repository README and docs/CURRENT_STATE.md describe a real minimal Node A ↔ Node B runtime:

Identity → Protocol → Transport adapter → socket

The application path is:

Node A → TCP → HELLO/WELCOME/AUTH → authenticated peer → message → response

Documented capabilities include:
- Ed25519 identity and proof-of-possession;
- NodeID derived from SHA-256(public key);
- persistent local CLI identity;
- TCP transport behind an internal transport contract;
- frame-size and malformed/truncated/coalesced-frame handling;
- optional trusted introductions using a sponsor's Ed25519 signature;
- Linux and Windows executable builds and Android APK build.

This is a real communication foundation, not a complete ecosystem.

## 2. Evidence checked in this audit

For baseline commit 39271deb62504a16e03373275813c4363dae7c05:
- combined status p2p/evidence = success;
- push workflows returned completed/success for the P2P Linux executable, Windows executable, Android APK, trusted introductions, and the listed SES contract workflows.

These results prove only the paths exercised by those workflows. They do not prove all physical devices, all LAN configurations, Internet-wide operation or production readiness.

## 3. What is not established

The current README / Current State explicitly distinguish the prototype from features not yet provided:
- automatic peer discovery;
- NAT traversal;
- relay infrastructure;
- end-to-end encryption;
- advanced authorization;
- GUI and automatic installation;
- production-grade Internet deployment.

The repository also explicitly warns that Android ↔ Windows ADB integration is not evidence of physical LAN operation, and cryptographic authentication is not a global Trust system.

## 4. Proposed next demonstrator — one real-world two-node proof

Do not add a new subsystem. First define and execute a bounded physical-device test using the existing CLI and protocol.

**Candidate acceptance contract:**
1. Two separate physical devices are used, not two processes on one host and not an ADB bridge.
2. Both run the repository's existing P2P executable or documented Android package.
3. Node A and Node B use distinct persistent identities.
4. A message is sent and the receiver's actual receipt is evidenced.
5. A negative case confirms that a peer not satisfying the configured trusted-introduction rule is rejected before application message acceptance.
6. Record OS/device/network topology, exact artifact or commit, commands, logs, test result and limitations.
7. Repeat the test enough times to distinguish a reproducible result from a one-off success.

This is a proposed test, not a claim that it has been run.

## 5. Separation of concerns

Do not conflate:
- network reachability with identity;
- identity authentication with social trust;
- voucher validation with a complete trust graph;
- message receipt with reliable distributed synchronization;
- TCP transport with peer discovery or NAT traversal.

Any future feature must have a concrete GAP and its own contract.

## 6. Safety boundary

This document does not authorize changes to main, src, protocol, trust semantics or workflows. It does not authorize a new PR or merge. No P2P code was changed by this documentation work.

## 7. Sources

- README.md at baseline commit.
- docs/CURRENT_STATE.md (repository snapshot dated 2026-10-19; must be reconciled with later changes when the engineering audit resumes).
- GitHub Actions push workflow results for baseline commit 39271deb62504a16e03373275813c4363dae7c05.
- Historical two-stream checkpoint P2P_60-24_STAN_DWUTOROWY_2026-12-19.md in the ChatGPT Library.

**Next state:** P2P demo foundation exists; physical two-device LAN proof remains a candidate evidence gap, not an assumed feature request.
