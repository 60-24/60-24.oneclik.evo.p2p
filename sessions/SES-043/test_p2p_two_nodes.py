"""SES-043 contract: two independent local P2P nodes exchange a message.

The transport remains an implementation detail; the observable contract is two independently
started processes, a connection, request delivery, and a response.

Delivery is proven on both sides (Issue #33, audit GAP-090-A): node A must see the response, and
node B must report that it *received* the message. Everything goes through the public CLI
(``--listen`` / ``--connect``), so the test does not depend on the wire frame format.
"""

from __future__ import annotations

import socket
import subprocess
import sys
import time


NODE_MODULE = "src.p2p.node"
MESSAGE = "ping-from-A"
READY_TIMEOUT = 10.0  # seconds to wait for node B to start listening
IO_TIMEOUT = 5  # seconds for each node process


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def _connect_once_listening(address: str) -> subprocess.CompletedProcess:
    """Run node A until node B accepts the connection.

    Node B prints nothing before a peer connects, and probing its port would consume the only
    connection it accepts, so readiness cannot be observed directly. Instead node A is retried
    while it reports ``Connection refused`` (B has not bound its socket yet). A refused attempt
    never reaches B, so it consumes nothing; once B is listening, the kernel accepts the
    connection even before B calls ``accept``. Any other outcome is returned as is.
    """
    deadline = time.monotonic() + READY_TIMEOUT
    while True:
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                NODE_MODULE,
                "--connect",
                address,
                "--node-id",
                "A",
                "--message",
                MESSAGE,
            ],
            capture_output=True,
            text=True,
            timeout=IO_TIMEOUT,
        )
        if (
            result.returncode != 0
            and "Connection refused" in result.stderr
            and time.monotonic() < deadline
        ):
            time.sleep(0.05)
            continue
        return result


def test_two_independent_nodes_exchange_message() -> None:
    """A and B must communicate as separate OS processes, and B must receive the message."""
    port = _free_port()
    address = f"127.0.0.1:{port}"

    node_b = subprocess.Popen(
        [
            sys.executable,
            "-m",
            NODE_MODULE,
            "--listen",
            address,
            "--node-id",
            "B",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    try:
        node_a = _connect_once_listening(address)
        assert node_a.returncode == 0, f"node A failed: {node_a.stderr!r}"

        # Client's view: the response arrived.
        assert "pong-from-B" in node_a.stdout

        # Server's view: B handled one connection and exits by itself, so its output is complete.
        try:
            b_stdout, b_stderr = node_b.communicate(timeout=IO_TIMEOUT)
        except subprocess.TimeoutExpired:
            node_b.kill()
            b_stdout, b_stderr = node_b.communicate()
            raise AssertionError(
                f"node B did not finish after node A's exchange; stdout={b_stdout!r} stderr={b_stderr!r}"
            )
        assert node_b.returncode == 0, f"node B failed: {b_stderr!r}"
        assert f"node B received from A: {MESSAGE}" in b_stdout, (
            f"node B did not report receiving the message; stdout={b_stdout!r}"
        )
    finally:
        if node_b.poll() is None:
            node_b.terminate()
            try:
                node_b.wait(timeout=2)
            except subprocess.TimeoutExpired:
                node_b.kill()
                node_b.wait(timeout=2)
