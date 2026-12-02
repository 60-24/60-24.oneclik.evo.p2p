"""SES-090 follow-up F1: pin the signed-frame size boundary (variant A, characterization).

``MAX_FRAME_SIZE`` limits the whole wire frame, not the user text. Since SES-090 the
application frame is ``MSG <seq> <signature_b64> <text>``, which adds a fixed overhead,
so the largest accepted text is ``MAX_FRAME_SIZE - 1 - overhead``. Before SES-090 the
frame was the plain text, so the text limit was ``MAX_FRAME_SIZE - 1``.

These tests describe the behavior as it is. They do not change it. See
``sessions/SES-090/F1_FRAME_SIZE_BOUNDARY.md``. If the limit is ever changed on purpose
(for example variant B or C of that document), these tests must be updated together with it.
"""

import threading

import pytest

from src.p2p import node as node_module
from src.p2p.node import P2PNode
from src.p2p.protocol import msg

IO_TIMEOUT = 5

PRODUCTION_MAX_FRAME_SIZE = 64 * 1024
# "MSG " + "1" + " " + 88 base64 characters of a 64-byte signature + " " = 95 bytes (seq = 1).
FRAME_OVERHEAD_SEQ_1 = 95
MAX_ACCEPTED_TEXT = PRODUCTION_MAX_FRAME_SIZE - 1 - FRAME_OVERHEAD_SEQ_1  # 65440


@pytest.fixture
def pair(tmp_path, monkeypatch):
    # Identities are persisted under the home directory: keep them inside tmp_path.
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    server = P2PNode("B")
    client = P2PNode("A")
    server._server.settimeout(IO_TIMEOUT)
    try:
        yield server, client
    finally:
        server.close()
        client.close()


def _listen_in_thread(server):
    result = {}

    def run():
        try:
            result["response"] = server.listen_once()
        except Exception as exc:  # captured for assertions
            result["error"] = exc

    thread = threading.Thread(target=run, daemon=True)
    thread.start()
    return thread, result


def _exchange(pair, text):
    """Send ``text`` once; return (client_response_or_exception, listener_result)."""
    server, client = pair
    thread, result = _listen_in_thread(server)
    try:
        outcome = client.send(server.bound_host, server.bound_port, text)
    except (ValueError, OSError) as exc:
        outcome = exc
    thread.join(timeout=IO_TIMEOUT + 3)
    assert not thread.is_alive(), "listener did not terminate"
    return outcome, result


def test_production_frame_limit_is_unchanged():
    assert node_module.MAX_FRAME_SIZE == PRODUCTION_MAX_FRAME_SIZE


def test_frame_overhead_matches_the_frame_builder():
    assert len(msg(1, b"\x00" * 64, "")) == FRAME_OVERHEAD_SEQ_1
    assert MAX_ACCEPTED_TEXT == 65440


def test_text_at_the_limit_is_delivered(pair):
    text = "x" * MAX_ACCEPTED_TEXT
    outcome, result = _exchange(pair, text)
    assert "error" not in result, result.get("error")
    assert outcome == result["response"]
    assert pair[0].last_message == text


@pytest.mark.parametrize(
    "length",
    [MAX_ACCEPTED_TEXT + 1, PRODUCTION_MAX_FRAME_SIZE - 1, PRODUCTION_MAX_FRAME_SIZE],
)
def test_text_above_the_limit_is_rejected_and_not_recorded(pair, length):
    outcome, result = _exchange(pair, "x" * length)
    assert isinstance(result.get("error"), ValueError)
    assert str(result["error"]) == "frame exceeds maximum size"
    assert isinstance(outcome, (ValueError, OSError))
    assert getattr(pair[0], "last_message", None) != "x" * length


def test_limit_counts_bytes_not_characters_at_the_limit(pair):
    # 32720 two-byte characters = 65440 bytes: delivered.
    text = "é" * (MAX_ACCEPTED_TEXT // 2)
    assert len(text.encode("utf-8")) == MAX_ACCEPTED_TEXT
    outcome, result = _exchange(pair, text)
    assert "error" not in result, result.get("error")
    assert outcome == result["response"]
    assert pair[0].last_message == text


def test_limit_counts_bytes_not_characters_above_the_limit(pair):
    # 32721 two-byte characters = 65442 bytes: rejected although only 32721 characters.
    text = "é" * (MAX_ACCEPTED_TEXT // 2 + 1)
    assert len(text.encode("utf-8")) == MAX_ACCEPTED_TEXT + 2
    outcome, result = _exchange(pair, text)
    assert isinstance(result.get("error"), ValueError)
    assert str(result["error"]) == "frame exceeds maximum size"
    assert isinstance(outcome, (ValueError, OSError))
    assert getattr(pair[0], "last_message", None) != text
