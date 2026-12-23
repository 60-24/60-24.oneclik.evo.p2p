# Future Plan: Local AI and Distributed Compute Node

**Project:** P2P 60-24 OneClick Evo Positiv  
**Status:** FUTURE PLAN / CONCEPT ONLY / NOT APPROVED ARCHITECTURE / NOT IMPLEMENTED  
**Recorded:** 2026-12-23  
**Scope:** Long-term capability; no current runtime or kernel change authorized by this document.

## 1. Intent

Preserve a future direction in which a user's local P2P node can optionally include a compact AI model that runs on the user's own device. The same device may also choose to contribute a limited share of its available compute capacity to a distributed compute fabric formed by participating P2P nodes.

The long-term picture is a user-owned, globally distributed computing resource — metaphorically a "global P2P server room" — not a centrally controlled server room.

## 2. Two distinct capabilities

### A. Personal Local AI

- Run a compact/quantized model locally on the user's device.
- Prefer local inference where practical, reducing dependence on remote services and preserving user control.
- Investigate small model families and quantization formats such as INT8 and INT4.
- Evaluate CPU, GPU and NPU execution according to the actual device.
- Treat runtimes such as llama.cpp and ONNX Runtime as candidates for later evaluation, not technology decisions.

### B. Optional Distributed Compute Participation

- A node may offer a user-defined portion of spare compute capacity to other participants.
- Participation is opt-in, visible and revocable by the node owner.
- The owner controls resource limits, availability windows and the ability to pause or leave.
- Local personal inference and contribution to network compute are separate capabilities; either may be used without the other.

## 3. Possible future responsibilities

Subject to later research and human approval, a future design may need:

- capability discovery (CPU/GPU/NPU, memory and available capacity);
- task description, eligibility and scheduling;
- resource quotas, priorities and graceful cancellation;
- isolation of remote workloads from the user's personal environment;
- data minimization and explicit rules for what task inputs/outputs may leave a node;
- provenance, result validation and handling of failed or untrusted work;
- accounting of contributed resources without introducing a financial token, payment or global person score.

These are research topics, not a proposed implementation specification.

## 4. Invariants and boundaries

1. **User sovereignty:** no compute is shared without explicit user consent.
2. **Local-first:** a local AI model remains useful even when the node does not contribute to distributed compute.
3. **Optionality:** AI inference and compute contribution must be independently switchable.
4. **Resource safety:** the user sets limits; workloads must not silently consume all device resources.
5. **Isolation:** executing a remote task must not grant it access to private files, credentials or unrelated local processes.
6. **Privacy by design:** do not assume that prompts, personal data, model files or arbitrary local data are shared with the network.
7. **Minimal kernel:** do not add model runtimes, schedulers or accelerator-specific dependencies to the minimal P2P kernel. Consider future specialist modules only after a demonstrated need.
8. **Governance:** network participation does not create an obligation to be online, provide uptime or serve other nodes.

## 5. Relationship to the project

Conceptual progression:

**Local P2P Node → optional Local AI capability → optional Compute capability → distributed P2P compute fabric**

This is a future capability path, not a change to the current node ontology, trust model, protocol, kernel or runtime.

The idea must remain consistent with the project's existing principles: human control, local/contextual trust, no opaque global reputation score, and no financial-token/payment system.

## 6. Research questions for a future phase

- Which compact models provide useful capability on low-cost hardware?
- What are the real memory, storage, latency, energy and thermal requirements?
- Which quantization/runtime combinations work across CPU, GPU and NPU devices?
- Which workloads can be safely divided or assigned to independent nodes?
- How can a task be isolated and its result validated without trusting the executing node?
- What minimum metadata is needed for capability discovery and scheduling?
- How can the network avoid creating a central coordinator or mandatory always-on infrastructure?
- What user interface makes consent, resource limits and revocation unambiguous?

## 7. Activation criteria

Do not start implementation merely because this plan exists.

A future proposal should first establish:
- a concrete user need and bounded use case;
- a measured low-cost hardware baseline;
- a threat model and privacy boundary;
- a minimal task contract and isolation model;
- compatibility with the current P2P architecture and governance;
- tests and evidence criteria.

Any protocol, trust, security, data-model or cross-layer change remains subject to the project's approval process.

## 8. Current decision

**Preserve as a future plan. Do not implement now.**

Current priority remains understanding, verifying and stabilizing the existing minimal P2P foundation. This plan must not expand the kernel or divert current work into AI runtime, model serving or distributed task scheduling.
