"""Static safety check (Issue #25): destructive cleanup in tests, scripts and workflows.

What it enforces, without running anything destructive:

1. Every destructive operation found in the repository (Python calls such as ``rmtree`` or
   ``unlink``; shell / PowerShell / batch commands such as ``rm``, ``Remove-Item``, ``rd``,
   ``del``, ``git clean``, ``find -delete``) must appear in ``ALLOWED_OPERATIONS`` below.
   Adding a new one makes this test fail until a human has reviewed it and added it here on
   purpose.
2. No destructive operation, allowed or not, may name a target that can reach ``$HOME``, the
   repository root or an unrelated path: no variable expansion, no ``~``, no absolute path,
   no ``..``, no wildcard-only or root-like target.
3. An allowed operation must match a strict, fixed-literal pattern (one relative name).
4. The detector is itself tested on synthetic unsafe examples, so the check cannot silently
   become empty.

Scope: detection only. It does not delete, create or modify anything. It does not touch
production code, and it is not a sandbox: it reads source text. The Python scan uses the
``ast`` module; shell-like files are scanned line by line, so unusual quoting could in
principle hide a command (limitation, stated in the PR report).

Pytest's ``tmp_path`` and ``tempfile.TemporaryDirectory`` own and remove their directories
themselves, so tests that use them need no cleanup code and are not flagged.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
THIS_FILE = Path(__file__).resolve()

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "node_modules", "dist", "build", ".venv", "venv"}
SCANNED_SUFFIXES_SHELL = {".yml", ".yaml", ".sh", ".ps1", ".bat", ".cmd", ".gradle", ".java", ".kt"}
SCANNED_NAMES_SHELL = {"Makefile", "Dockerfile"}

# (repo-relative posix path, stripped line) pairs that a human has reviewed.
# Both are a fixed, relative, literal directory name inside the CI checkout, created by the
# step itself a few lines later (``--output demo-output``); no variable is expanded.
ALLOWED_OPERATIONS = {
    (
        ".github/workflows/beta-local-execution.yml",
        "Remove-Item -Recurse -Force demo-output -ErrorAction SilentlyContinue",
    ),
    (
        ".github/workflows/build-system-builder-demo.yml",
        "Remove-Item -Recurse -Force demo-output -ErrorAction SilentlyContinue",
    ),
}

# Strict form of an allowed PowerShell removal: one plain relative name, nothing else.
_ALLOWED_REMOVE_ITEM = re.compile(
    r"^Remove-Item -Recurse -Force [A-Za-z0-9][A-Za-z0-9._-]* -ErrorAction SilentlyContinue$"
)

# Python callables that delete filesystem entries.
# Unambiguous names are flagged on any receiver (``Path(...).unlink()``, ``shutil.rmtree``).
_PY_ALWAYS = {"rmtree", "removedirs", "unlink", "rmdir"}
# Ambiguous names (``bytes.replace``, ``list.remove``, ``str.rename``-like helpers) are flagged only
# when called on the ``os`` / ``shutil`` modules or imported from them, so that ordinary string and
# list methods are not false positives. ``pathlib.Path.rename/replace`` is therefore not detected
# (stated limitation: they move rather than delete).
_PY_OS_ONLY = {"remove", "rename", "replace", "truncate", "move"}
_PY_MODULES = {"os", "shutil"}

# Shell-like destructive commands (word-bounded, so ``format`` or ``remove_item`` do not match).
_SHELL_DESTRUCTIVE = re.compile(
    r"""(?ix)
    (?:
        (?:^|[\s;&|(`'"])
        (?:
            rm(?=\s)
          | rmdir(?=\s)
          | unlink(?=\s)
          | shred(?=\s)
          | Remove-Item\b
          | ri(?=\s+-)
          | rd(?=\s)
          | del(?=\s)
          | erase(?=\s)
          | git\s+clean\b
          | git\s+rm\b
          | find\b[^\n]*-delete\b
        )
      # JVM / Kotlin method calls (File.delete, deleteRecursively, Files.deleteIfExists, ...)
      | \.delete\w*\s*\(
      # Gradle ``Delete`` task (the usual Android ``clean`` template)
      | \btype\s*:\s*Delete\b
    )
    """
)

# Anything in a destructive line that can widen the target beyond one literal relative name.
_UNSAFE_TARGET = re.compile(
    r"""(?ix)
    \$\{?[A-Za-z_]            # $VAR or ${VAR}
  | \$env:                    # PowerShell environment variable
  | \$\(                      # command substitution
  | %[A-Za-z_]+%              # cmd.exe variable
  | ~                         # home shorthand
  | \bPath\.home\b | \bexpanduser\b | \bgetcwd\b
  | (?:^|[\s"'=])/            # absolute POSIX path or root
  | [A-Za-z]:[\\/]            # Windows drive path
  | \.\.                      # parent traversal
  | \*                        # wildcard
    """
)


def _iter_files():
    for path in sorted(REPO_ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.relative_to(REPO_ROOT).parts):
            continue
        if path.resolve() == THIS_FILE:
            continue
        yield path


def _python_findings(source: str, rel: str):
    findings = []
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return [(rel, 0, "<unparseable python>")]
    lines = source.splitlines()
    # Names brought in with ``from os import remove`` / ``from shutil import move as mv``.
    imported: dict[str, str] = {}  # local name -> original name in os / shutil
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module in _PY_MODULES:
            for alias in node.names:
                imported[alias.asname or alias.name] = alias.name
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if isinstance(func, ast.Attribute):
            receiver = func.value.id if isinstance(func.value, ast.Name) else None
            flagged = func.attr in _PY_ALWAYS or (
                func.attr in _PY_OS_ONLY and receiver in _PY_MODULES
            )
        elif isinstance(func, ast.Name):
            original = imported.get(func.id)
            flagged = (
                func.id in _PY_ALWAYS
                or original in _PY_ALWAYS
                or original in _PY_OS_ONLY
            )
        else:
            flagged = False
        if flagged:
            findings.append((rel, node.lineno, lines[node.lineno - 1].strip()))
    return findings


def _shell_findings(source: str, rel: str):
    findings = []
    for number, line in enumerate(source.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("#") or stripped.startswith("//"):
            continue
        if _SHELL_DESTRUCTIVE.search(stripped):
            findings.append((rel, number, stripped))
    return findings


def scan_text(rel: str, source: str):
    """Return ``(path, line_number, stripped_line)`` for every destructive operation found."""
    if rel.endswith(".py"):
        return _python_findings(source, rel)
    return _shell_findings(source, rel)


def scan_repository():
    findings = []
    for path in _iter_files():
        rel = path.relative_to(REPO_ROOT).as_posix()
        is_python = path.suffix == ".py"
        is_shell = path.suffix in SCANNED_SUFFIXES_SHELL or path.name in SCANNED_NAMES_SHELL
        if not (is_python or is_shell):
            continue
        try:
            source = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            findings.append((rel, 0, "<not utf-8>"))
            continue
        findings.extend(scan_text(rel, source))
    return findings


# --- the repository ----------------------------------------------------------------------


def test_every_destructive_operation_is_reviewed_and_allow_listed():
    unreviewed = [
        f"{rel}:{number}: {line}"
        for rel, number, line in scan_repository()
        if (rel, line) not in ALLOWED_OPERATIONS
    ]
    assert not unreviewed, (
        "destructive operation(s) not in ALLOWED_OPERATIONS (human review required; "
        "see AGENTS.md and Issue #25):\n" + "\n".join(unreviewed)
    )


def test_allow_list_has_no_stale_entries():
    present = {(rel, line) for rel, _number, line in scan_repository()}
    stale = sorted(ALLOWED_OPERATIONS - present)
    assert not stale, f"allow-listed operation no longer exists, remove it: {stale}"


def test_no_destructive_operation_can_reach_home_root_or_unrelated_paths():
    unsafe = [
        f"{rel}:{number}: {line}"
        for rel, number, line in scan_repository()
        if _UNSAFE_TARGET.search(line)
    ]
    assert not unsafe, "destructive operation with a variable, absolute or traversing target:\n" + "\n".join(unsafe)


def test_allowed_operations_are_one_fixed_relative_name():
    for rel, line in sorted(ALLOWED_OPERATIONS):
        assert _ALLOWED_REMOVE_ITEM.fullmatch(line), (rel, line)
        assert not _UNSAFE_TARGET.search(line), (rel, line)
        assert (REPO_ROOT / rel).is_file(), rel


# --- the detector itself (synthetic text only; nothing is executed or deleted) -----------


@pytest.mark.parametrize(
    "rel, text",
    [
        ("a.sh", 'rm -rf "$HOME"'),
        ("a.sh", "rm -rf ${TEST_DIR}/"),
        ("a.sh", "rm -rf /"),
        ("a.sh", "rm -rf ~/.p2p60-24"),
        ("a.sh", "git clean -fdx"),
        ("a.sh", "find . -name '*.key' -delete"),
        ("a.yml", "          Remove-Item -Recurse -Force $env:USERPROFILE"),
        ("a.yml", "          Remove-Item -Recurse -Force ..\\other"),
        ("a.cmd", "rd /s /q %USERPROFILE%"),
        ("a.cmd", "del /q C:\\Users\\x\\*"),
        ("A.java", "d.deleteRecursively();"),
        ("A.java", "java.nio.file.Files.deleteIfExists(p);"),
        ("A.java", "new java.io.File(dir).delete();"),
        ("build.gradle", "task clean(type: Delete) { delete rootProject.buildDir }"),
        ("a.py", "import shutil\nshutil.rmtree(path)"),
        ("a.py", "from pathlib import Path\nPath.home().unlink()"),
        ("a.py", "import os\nos.remove(p)"),
        ("a.py", "import os\nos.replace(a, b)"),
        ("a.py", "from os import remove\nremove(p)"),
        ("a.py", "from shutil import rmtree as wipe\nwipe(p)"),
        ("a.py", "import shutil\nshutil.move(a, b)"),
        ("a.py", "from pathlib import Path\nPath(p).rmdir()"),
    ],
)
def test_detector_flags_destructive_operations(rel, text):
    assert scan_text(rel, text), f"detector missed: {text!r}"


@pytest.mark.parametrize(
    "rel, text",
    [
        ("a.sh", 'rm -rf "$HOME"'),
        ("a.sh", "rm -rf ${TEST_DIR}/"),
        ("a.sh", "rm -rf /"),
        ("a.sh", "rm -rf ~/.p2p60-24"),
        ("a.yml", "          Remove-Item -Recurse -Force $env:USERPROFILE"),
        ("a.yml", "          Remove-Item -Recurse -Force ..\\other"),
        ("a.cmd", "rd /s /q %USERPROFILE%"),
        ("a.cmd", "del /q C:\\Users\\x\\*"),
    ],
)
def test_unsafe_target_detector_flags_dangerous_targets(rel, text):
    (_, _, line), = scan_text(rel, text)
    assert _UNSAFE_TARGET.search(line), f"target check missed: {line!r}"


def test_detector_accepts_the_reviewed_line_and_ignores_unrelated_text():
    reviewed = "Remove-Item -Recurse -Force demo-output -ErrorAction SilentlyContinue"
    (found,) = scan_text("w.yml", "          " + reviewed)
    assert found[2] == reviewed
    assert _ALLOWED_REMOVE_ITEM.fullmatch(reviewed)
    assert not _UNSAFE_TARGET.search(reviewed)

    harmless = "\n".join(
        [
            "# rm -rf /  (comment)",
            "echo format the disk later",
            "name: remove_item_docs",
            "python -m pytest -q tmp_path_tests",
        ]
    )
    assert scan_text("w.yml", harmless) == []
    assert scan_text("t.py", "def remove_thing(): pass\nx = tmp_path / 'a'\n") == []


def test_detector_has_no_false_positive_on_ordinary_string_and_list_methods():
    # Regression: ``bytes.replace`` in tests/test_message_integrity.py (PR #20) was flagged.
    source = "\n".join(
        [
            'a = lambda line: line.replace(b"x", b"y")',
            'b = "abc".replace("a", "b")',
            "items = [1, 2]\nitems.remove(1)",
            "name = path.name.rename_suffix('x')",
            "def replace(x): return x\nreplace(1)",
        ]
    )
    assert scan_text("t.py", source) == []
