"""Two-node contract for the downloadable P2P program.

Updated: the original standalone ``p2p_node.py`` no longer exists in the repository; the
runtime entrypoint is ``demo/p2p_node_cli.py`` (package ``src/p2p``). The purpose of the test
is unchanged: two independent OS processes, A connects to B, sends ``ping-from-A`` and receives
``pong-from-B``. Additionally B's own output is now asserted, so the test shows that B received
the message and does not rely on the response alone.
"""

from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
NODE = ROOT / "demo" / "p2p_node_cli.py"


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def test_downloadable_program_connects_two_independent_nodes(tmp_path: Path) -> None:
    # The CLI stores its persistent identity under the user's home directory; point both
    # variables at pytest's tmp_path (owned and removed by pytest) so the test writes nothing
    # to the real home. No cleanup code here by design.
    # demo/p2p_node_cli.py imports ``src.p2p``; when run as a script the repository root is
    # not on sys.path, so the test sets it itself instead of relying on the caller's environment.
    env = dict(os.environ, HOME=str(tmp_path), USERPROFILE=str(tmp_path), PYTHONPATH=str(ROOT))
    port = _free_port()
    address = f"127.0.0.1:{port}"

    node_b = subprocess.Popen(
        [sys.executable, str(NODE), "--listen", address, "--node-id", "B"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=ROOT,
        env=env,
    )
    try:
        time.sleep(0.1)
        node_a = subprocess.run(
            [
                sys.executable,
                str(NODE),
                "--connect",
                address,
                "--node-id",
                "A",
                "--message",
                "ping-from-A",
            ],
            capture_output=True,
            text=True,
            timeout=5,
            check=True,
            cwd=ROOT,
            env=env,
        )
        assert "pong-from-B" in node_a.stdout
        server_out, _ = node_b.communicate(timeout=5)
        assert node_b.returncode == 0
        assert "ping-from-A" in server_out
    finally:
        if node_b.poll() is None:
            node_b.kill()
            node_b.communicate()
