"""Integration: a fresh ``specify init`` project receives the channel section.

Feature 122 — Super↔Sub Communication Channel（协议优先 + stdio 回退）, US5 / task T035.

Pins the migration-compatibility half of FR-026 / FR-030 through three readings:

1. A fresh project initialized with ``specify init`` carries the communication-channel
   section on its runtime copy of the superagent definitions page, and exactly one
   pointer line on its subagent definitions page.
2. The framework's own runtime mirror (``.specify/shared/definitions/superagent-definitions.md``)
   is byte-identical to the framework source on that section — the mirror-pair duty of
   SC-010 (the "runtime copy vs framework source, byte-identical on the channel
   section" reading).
3. The fresh project's copy equals the framework source section under the existing,
   documented ``specify init`` projection (``specify_cli.rewrite_paths`` —
   source-form ``scripts/…`` / ``skills/…`` references land in ``.specify/`` runtime
   form). The projection's owner is the CLI module itself, imported, never
   re-implemented here; a fresh copy that differs *beyond* that projection fails.

Red-first: authored after pkg1 landed the channel section, so the authoring-time red
is reproduced against a throwaway checkout of ``BASELINE``, where ``specify init``
copies a framework source without the channel section and the assertions fail on the
named missing-section check. The reading is recorded in ``verification.md`` (T037).
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.integration

REPO_ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/superagent-definitions.md"
SUBAGENT_REL = "shared/definitions/subagent-definitions.md"
RUNTIME_OWNER_REL = ".specify/" + OWNER_REL
CHANNEL_HEADING = "## Communication Channel (通信通道)"
POINTER_MARKER = "Communication channel pointer"


def _run_init(project: Path) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(REPO_ROOT / "src") + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    return subprocess.run(
        [
            sys.executable,
            "-c",
            "from specify_cli import main; main()",
            "init",
            "--here",
            "--ai",
            "qoder",
            "--script",
            "sh",
            "--no-git",
        ],
        cwd=str(project),
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )


def _section(text: str, heading: str) -> str:
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    inside = False
    for line in lines:
        if not inside:
            if line.rstrip("\n") == heading:
                inside = True
                out.append(line)
            continue
        if line.startswith("## "):
            break
        out.append(line)
    return "".join(out)


def _rewrite(text: str) -> str:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(REPO_ROOT / "src") + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    proc = subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "import specify_cli, sys\n"
                "sys.stdout.write(specify_cli.rewrite_paths(sys.stdin.read()))\n"
            ),
        ],
        input=text,
        capture_output=True,
        text=True,
        timeout=120,
        env=env,
    )
    assert proc.returncode == 0, proc.stderr
    return proc.stdout


def test_fresh_init_carries_the_channel_section(tmp_path):
    source_owner = REPO_ROOT / OWNER_REL
    assert source_owner.is_file(), f"artifact missing: framework source {OWNER_REL}"
    source_text = source_owner.read_text(encoding="utf-8")
    source_section = _section(source_text, CHANNEL_HEADING)
    assert source_section.strip(), (
        f"artifact missing: the framework source {OWNER_REL} carries no {CHANNEL_HEADING!r}"
    )

    # Reading 2: the framework's own runtime mirror keeps the section byte-identical.
    runtime_mirror = REPO_ROOT / RUNTIME_OWNER_REL
    assert runtime_mirror.is_file(), (
        f"artifact missing: the runtime mirror {RUNTIME_OWNER_REL}"
    )
    mirror_section = _section(runtime_mirror.read_text(encoding="utf-8"), CHANNEL_HEADING)
    assert mirror_section.encode("utf-8") == source_section.encode("utf-8"), (
        "the framework runtime mirror's channel section is not byte-identical to the source"
    )

    # Reading 1 + 3: a fresh project receives the section, projected by the
    # existing init flow exactly as every other runtime copy is.
    project = tmp_path / "fresh"
    project.mkdir()
    proc = _run_init(project)
    assert proc.returncode == 0, (
        f"specify init failed (rc={proc.returncode})\n"
        f"stdout:\n{proc.stdout[-4000:]}\nstderr:\n{proc.stderr[-4000:]}"
    )

    runtime_owner = project / ".specify" / OWNER_REL
    assert runtime_owner.is_file(), (
        f"artifact missing: a fresh init produced no .specify/{OWNER_REL}"
    )
    runtime_section = _section(runtime_owner.read_text(encoding="utf-8"), CHANNEL_HEADING)
    assert runtime_section.strip(), (
        "the runtime copy of the superagent definitions page carries no "
        f"{CHANNEL_HEADING!r} section after a fresh specify init"
    )
    projected = _rewrite(source_section)
    assert runtime_section.encode("utf-8") == projected.encode("utf-8"), (
        "the fresh project's channel section differs from the framework source beyond "
        "the documented specify-init path projection"
    )
    # The projection is real (not an accidental no-op): the section's source-form
    # references must reach the fresh copy in runtime form.
    assert "`scripts/python/channel-probe.py`" in source_section
    assert ".specify/scripts/python/channel-probe.py" in runtime_section

    source_subagent = (REPO_ROOT / SUBAGENT_REL).read_text(encoding="utf-8")
    source_pointer_lines = [
        line for line in source_subagent.splitlines() if POINTER_MARKER in line
    ]
    assert len(source_pointer_lines) == 1, (
        f"the framework source {SUBAGENT_REL} must carry exactly one channel pointer line, "
        f"found {len(source_pointer_lines)}"
    )
    runtime_subagent = (project / ".specify" / SUBAGENT_REL).read_text(encoding="utf-8")
    runtime_pointer_lines = [
        line for line in runtime_subagent.splitlines() if POINTER_MARKER in line
    ]
    assert len(runtime_pointer_lines) == 1, (
        "the fresh project's subagent definitions page must carry exactly one channel "
        f"pointer line, found {len(runtime_pointer_lines)}"
    )
    assert "§ Communication Channel (通信通道)" in runtime_pointer_lines[0]
