"""Regression test (Issue #25 follow-up): tests must never write into the real home directory.

Uses a unique node label per test, so the identity file it creates cannot be confused with the
persistent keys for the common labels ``A`` and ``B`` that may already exist in a real home.
Nothing here deletes anything; the isolated home belongs to pytest.
"""

from __future__ import annotations

import os
import subprocess
import sys
import textwrap
import uuid
from pathlib import Path

from src.p2p import node as node_module

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_home_is_isolated_in_process(isolated_home, real_home, tmp_path_factory):
    assert Path.home() == isolated_home
    assert str(isolated_home) != real_home
    assert isolated_home.is_dir() and not any(isolated_home.iterdir())
    assert tmp_path_factory.getbasetemp() in isolated_home.parents
    assert os.environ["HOME"] == os.environ["USERPROFILE"] == str(isolated_home)


def test_isolation_applies_without_requesting_the_fixture(real_home):
    # Guards the ``autouse=True`` of the conftest fixture: this test does not ask for it.
    assert os.path.expanduser("~") != real_home
    assert Path.home() != Path(real_home)


def test_homes_are_distinct_per_test(isolated_home, tmp_path_factory):
    # A second request for a home from the same factory is a different directory.
    assert tmp_path_factory.mktemp("home") != isolated_home


def test_identity_path_resolves_inside_the_isolated_home(isolated_home, real_home):
    path = node_module._identity_path_for_label("some-label")
    assert isolated_home in path.parents
    assert path.parent != Path(real_home) / node_module.IDENTITY_DIR_NAME


def test_in_process_identity_key_is_written_to_the_isolated_home_only(isolated_home, real_home):
    label = f"isolation-probe-{uuid.uuid4().hex}"
    identity_path = node_module._identity_path_for_label(label)
    real_path = Path(real_home) / node_module.IDENTITY_DIR_NAME / identity_path.name

    node_module._load_or_create_identity(identity_path)

    assert identity_path.is_file() and isolated_home in identity_path.parents
    assert not real_path.exists(), f"key leaked into the real home: {real_path}"


def test_subprocess_inherits_the_isolated_home_and_writes_its_key_there(isolated_home, real_home):
    label = f"isolation-probe-{uuid.uuid4().hex}"
    program = textwrap.dedent(
        """
        import sys
        from pathlib import Path
        from src.p2p import node
        path = node._identity_path_for_label(sys.argv[1])
        node._load_or_create_identity(path)
        print(Path.home())
        print(path)
        """
    )
    completed = subprocess.run(
        [sys.executable, "-c", program, label],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert completed.returncode == 0, completed.stderr
    child_home, child_path = completed.stdout.strip().splitlines()

    assert Path(child_home) == isolated_home
    assert Path(child_path).is_file() and isolated_home in Path(child_path).parents
    real_path = Path(real_home) / node_module.IDENTITY_DIR_NAME / Path(child_path).name
    assert not real_path.exists(), f"subprocess leaked a key into the real home: {real_path}"
