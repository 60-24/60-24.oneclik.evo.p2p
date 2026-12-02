# SES-090 follow-up F1 — signed-frame size boundary

Status: **documentation of current behavior (variant A). No code change.** Draft, not approved as a decision;
variants B and C remain open for the human.

## Behavior

`MAX_FRAME_SIZE = 64 * 1024` limits the whole wire frame (one line, terminator excluded), as defined in
SES-067. The receiver rejects a line of `MAX_FRAME_SIZE` bytes or more with `frame exceeds maximum size`.

Before SES-090 the application frame was the plain text, so the largest accepted text was **65535 bytes**.
Since SES-090 the frame is `MSG <seq> <signature_b64> <text>`. With `seq = 1` the fixed part is **95 bytes**
(`"MSG "` 4, `"1"` 1, space 1, 88 base64 characters of the 64-byte signature, space 1), so the largest accepted
text is **65440 bytes**. With one message per connection (a SES-090 decision) `seq` is always 1.

| Text length (bytes) | before SES-090 (`main` `9410b74`) | SES-090 (PR #20 head `9c71910`) |
| --- | --- | --- |
| 65440 | accepted | accepted |
| 65441 | accepted | rejected |
| 65535 | accepted | rejected |
| 65536 | rejected | rejected |

Measured on 2026-12-02 with two in-process nodes (isolated `HOME`).

## Limits of this description

- The sender does not validate the length. A text above the limit fails at the receiver; the client sees
  `incomplete frame`, the listener `frame exceeds maximum size`.
- No document found in `sessions/SES-067` to `SES-070` or `docs/PROJECT_OVERVIEW_FOR_HUMANS.md` defines a limit
  on the user text; the 64 KiB limit is described as a frame limit. Not searched: the repositories
  `p2p.oneclik` and `Html-P2P-60-24-`, and project documents kept outside GitHub.
- If a later change allows several messages per connection, the overhead grows with `seq` (up to 113 bytes),
  and the text limit shrinks accordingly.

## Tests

`tests/test_frame_size_boundary.py` pins the behavior above (8 tests): the production limit, the overhead
computed from the frame builder, delivery at 65440 bytes, rejection at 65441, 65535 and 65536 bytes, and
the same boundary for two-byte characters (the limit counts bytes, not characters).
Raising `MAX_FRAME_SIZE` by 128 on a throw-away copy makes 5 of the 8 fail. The file is **not yet registered in
the Linux/Windows workflows**; workflow files are owned by PR #32.

## Open for the human

Variants B (explicit text limit in `send`, YELLOW) and C (raise `MAX_FRAME_SIZE` by the overhead, YELLOW) are
not implemented. If either is chosen later, update the tests and this file together with the change.
