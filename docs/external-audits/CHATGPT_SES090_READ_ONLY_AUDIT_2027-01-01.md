# Independent Read-Only Review — SES-090 Message Integrity

**Date:** 2027-01-01  
**Reviewer:** ChatGPT (independent read-only review)  
**Status:** NON-NORMATIVE / REVIEW MATERIAL / NO MERGE OR IMPLEMENTATION AUTHORITY  
**Repository:** `60-24/60-24.oneclik.evo.p2p`  
**Main inspected:** `9f971211bc988b7c346b04fc0947ab20df7655fc`  
**PR:** [#20 — SES-090 signed, session-bound messages](https://github.com/60-24/60-24.oneclik.evo.p2p/pull/20)  
**PR head inspected:** `9c71910cb6ba3eb8e81a7342f6d5f798091b2e8f`  
**Implementation commit tested by CI:** `5829486dfeb7eca3d12c72b5e03766f746f9910e)

## 1. Scope and method

Read-only inspection of:
- current `main`: `src/p2p/{node,protocol,transport,trust}.py`, README, START_HERE, AGENTS, current-state and authority documents;
- PR #20: `src/p2p/{node,protocol}.py`, `tests/test_message_integrity.py`, SES-090 specification, closeout, CI results, mutation check, E2E results and response follow-up;
- GitHub Actions check-runs for the current main SHA, PR head and tested implementation commit.

No source was changed. No tests were run locally in this review. CI claims below were checked against GitHub's recorded workflow/check-run results and the branch's evidence files.

## 2. Baseline gap

On current `main`, the HELLO/WELCOME/AUTH handshake proves possession of the presented Ed25519 keys, but the application message sent after AUTH is plain text. The current main protocol context is V1.

The SES-090 specification describes a concrete relay/tampering failure: a relay can forward the handshake unchanged, replace the application line and have the listener record the altered line as a message from the authenticated peer.

This is a real message-integrity gap in the current main implementation. It is not evidence that the whole P2P system is production-ready or that its full Trust model exists.

## 3. SES-090 implementation reviewed

The PR changes the handshake context to V2 and introduces a signed application frame:

`MSG <seq> <signature_b64> <text>`

The signed payload binds:
- a message-specific context;
- the session identifier;
- sender NodeID;
- recipient NodeID;
- sequence number;
- UTF-8 byte length of the text;
- UTF-8 message bytes.

The session identifier is derived from a distinct context, both NodeIDs and both 32-byte handshake challenges. The message signature is Ed25519.

The inspected implementation also:
- rejects V1/V2 handshake mismatch;
- enforces canonical sequence and base64 encodings;
- verifies the signature before recording the message;
- checks sender, recipient and session binding through the signed payload;
- rejects unexpected sequence values;
- rejects extra bytes already buffered after the one permitted message.

## 4. Independent review result

**No additional blocking defect was identified in the inspected SES-090 message-signing path within its declared scope.**

The protocol construction is internally consistent with the written specification. The message signature covers the fields needed to prevent the reviewed relay from silently changing a message after forwarding the handshake. The session identifier uses fresh client and server challenges, and the parser rejects non-canonical encodings.

The test suite includes positive delivery, UTF-8 and empty messages, message mutation, wrong signer, wrong recipient, swapped identities, wrong session, sequence errors, malformed frames, non-canonical base64, replay across sessions, V1/V2 mismatch and coalesced trailing data.

This is a bounded code review, not a cryptographic proof or a complete security audit.

## 5. Evidence inspected

| Evidence | Result | Boundary |
|---|---|---|
| PR #20 implementation commit `5829486` | 13/13 check-runs successful | CI evidence for that commit |
| PR #20 implementation commit `5829486` | 8 pull-request workflow runs + 1 push workflow run successful | The push run is the P2P Runtime Demo |
| `tests/test_message_integrity.py` | 42 passed on Linux and 42 passed on Windows, as recorded in CI_RESULTS.md | Not rerun by this reviewer |
| Mutation check | 8/8 removed protections detected | Evidence recorded in MUTATION_CHECK.txt |
| E2E relay and two-process CLI | Tampered message rejected; ordinary two-process exchange succeeded | Local run recorded by SES-090 |
| PR #20 latest documentation-only head `9c71910` | 12/12 check-runs and 8/8 pull-request workflow runs successful | No new source/test change in this head |
| Current main `9f9712` | 17/17 check-runs successful | Does not include SES-090 source changes |

The current PR remains open and draft. No merge is implied by these results.

## 6. Residual risks — explicitly outside SES-090

These are material and must not be hidden by describing SES-090 as complete session security:

1. **Unauthenticated response:** `pong-from-B` is not signed. A relay can drop the application message and send the constant response itself; the client may report success without the real listener having received the message.
2. **No expected-server identity pinning:** the client verifies the key presented by the connected peer, but does not check it against an independently expected server identity. An active MITM can terminate a separate session using its own key. Message signing does not solve this identity-selection problem.
3. **No confidentiality:** messages are signed, not encrypted. SES-090 provides integrity/authentication of the message relative to the presented session identities, not end-to-end secrecy.
4. **Wire compatibility:** V1 and V2 peers reject each other. A deployment must coordinate rebuilding/updating communicating nodes.
5. **Environment boundary:** CI and local CLI evidence do not prove operation on arbitrary physical networks or on a physical Android device.
6. **Single-message connection model:** sequence starts at 1 and one message is accepted per connection. A future multi-message session would require an explicitly tested lifecycle and sequence policy.

The branch's `FOLLOWUP_SIGNED_RESPONSE.md` and open Issue #22 already identify the response-authentication and server-pinning work as separate follow-up design concerns. They should remain separate from the SES-090 scope unless the human explicitly changes that scope.

## 7. PR dependency context

The current open work is stacked:
- PRs #27, #29 and #34 are based on PR #20 and add tests/documentation around replay, wire-format vectors and frame-size boundaries.
- PR #32 is also based on PR #20 and adds CI/test integration work.
- PR #37 is stacked on PR #32 and includes the home-isolation follow-up from PR #36.

These branches should not be treated as independent merge candidates without reviewing their base relationships and duplicate/cherry-picked files. This review does not recommend a merge order.

## 8. Conclusion

- SES-090 addresses a real and reproducible message-integrity gap.
- The inspected implementation and recorded test evidence support the narrow claim that tampering with the signed application message is detected.
- No new blocking defect was found in the reviewed scope.
- SES-090 does **not** authenticate the response, pin the intended server identity, encrypt message contents or establish production readiness.
- Current `main` still contains the V1/plain-application-message implementation because PR #20 is not merged.
- Merge, release, migration and the next protocol scope remain human decisions.

**Review status:** READ-ONLY REVIEW COMPLETE FOR THE DECLARED SES-090 SCOPE.  
**Repository changes in this review:** none to `main`, `src/`, tests or workflows; this report is stored on a separate documentation branch only.
