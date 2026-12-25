"""Test environment isolation (follow-up to Issue #25).

Problem: ``src/p2p/node.py`` stores a node's private identity key under
``Path.home() / ".p2p60-24" / <sha256(label)[:16]>.key``. Tests that run the node (in process or
as a CLI subprocess with ``--node-id A`` / ``B``) therefore created private key files in the
developer's or runner's real home directory and never removed them. Labels ``A`` and ``B`` then
reused one persistent identity across runs and could collide with a real identity.

Fix: every test runs with ``HOME`` and ``USERPROFILE`` pointed at a fresh, test-owned directory
created by pytest's ``tmp_path_factory`` (pytest removes it itself; this module deletes nothing).
``Path.home()`` honours ``HOME`` on POSIX and ``USERPROFILE`` on Windows. Subprocesses started by
a test inherit the environment, so the CLI writes into the same isolated directory.

Scope: environment only. Nothing here changes production code, protocol behaviour or any test's
assertions. A test that needs its own home (``SES-044`` in PR #32 sets one) may still override it
with ``monkeypatch.setenv``; the later value wins.

Limits: the autouse fixture is function-scoped, so a module- or session-scoped fixture that
starts a process before the first test would still see the real environment (none exists at
this baseline). The ``pytest.ini`` next to this file anchors ``rootdir`` here, so this file is
also loaded when pytest is started from inside a test's own directory.
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

# Captured at import, before any fixture changes the environment.
REAL_HOME = os.path.expanduser("~")


@pytest.fixture(scope="session")
def real_home() -> str:
    """The home directory the process was started with (never written to by tests)."""
    return REAL_HOME


@pytest.fixture(autouse=True)
def isolated_home(tmp_path_factory, monkeypatch) -> Path:
    """Give every test its own home directory under pytest's temporary root."""
    home = tmp_path_factory.mktemp("home")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    if Path.home() != home:  # fail closed rather than silently run unisolated
        pytest.fail(f"could not isolate the home directory: Path.home()={Path.home()} expected={home}")
    return home
