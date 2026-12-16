"""Integration test (US3): consolidated threshold prompt (FR-011, SC-007).

Below threshold ``should_prompt`` is false and no prompt is surfaced; at/over
threshold ``should_prompt`` is true; ``mark-submitted`` resets
``count_since_submission`` to 0 and stamps ``submitted_at``.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from tests.script_api import feedback_utils

pytestmark = pytest.mark.integration


def _record(ws: Path, run_id: str, threshold: int, capsys):
    capsys.readouterr()
    feedback_utils.main([
        "--action", "record", "--workspace-root", str(ws),
        "--unit-id", "/speckit.plan", "--unit-type", "command",
        "--run-id", run_id, "--review", "R", "--points", "P",
        "--threshold", str(threshold),
    ])
    return json.loads(capsys.readouterr().out)


def test_below_threshold_no_prompt(feedback_store: Path, capsys):
    out = _record(feedback_store, "r1", 3, capsys)
    assert out["count_since_submission"] == 1
    assert out["should_prompt"] is False


def test_at_threshold_prompts(feedback_store: Path, capsys):
    _record(feedback_store, "r1", 3, capsys)
    _record(feedback_store, "r2", 3, capsys)
    out = _record(feedback_store, "r3", 3, capsys)
    assert out["count_since_submission"] == 3
    assert out["prompt_basis"] == "submitted"
    assert out["should_prompt"] is True


def _record_id(ws: Path, run_id: str, threshold: int, capsys) -> str:
    out = _record(ws, run_id, threshold, capsys)
    return out["id"]


def _framework_workspace(tmp_path: Path) -> Path:
    for name in ("templates", "skills", "shared", "scripts"):
        (tmp_path / name).mkdir()
    (tmp_path / "src" / "specify_cli").mkdir(parents=True)
    (tmp_path / ".specify" / "feedback").mkdir(parents=True)
    return tmp_path


def test_framework_hat_threshold_uses_open_entries(tmp_path: Path, capsys):
    ws = _framework_workspace(tmp_path)
    ids = [
        _record_id(ws, "f1", 3, capsys),
        _record_id(ws, "f2", 3, capsys),
    ]
    third = _record(ws, "f3", 3, capsys)
    assert third["framework_hat"] is True
    assert third["prompt_basis"] == "open"
    assert third["open_count"] == 3
    assert third["should_prompt"] is True
    ids.append(third["id"])

    for entry_id in ids:
        capsys.readouterr()
        feedback_utils.main([
            "--action", "dispose", "--workspace-root", str(ws),
            "--id", entry_id, "--to", "processed",
        ])
        assert json.loads(capsys.readouterr().out)["disposition"] == "processed"

    capsys.readouterr()
    feedback_utils.main(["--action", "status", "--workspace-root", str(ws)])
    status = json.loads(capsys.readouterr().out)
    assert status["framework_hat"] is True
    assert status["count_since_submission"] == 3
    assert status["open_count"] == 0
    assert status["prompt_count"] == 0
    assert status["should_prompt"] is False


def test_client_hat_threshold_stays_submission_based_after_dispose(feedback_store: Path, capsys):
    first = _record(feedback_store, "c1", 3, capsys)
    _record(feedback_store, "c2", 3, capsys)
    third = _record(feedback_store, "c3", 3, capsys)
    assert third["framework_hat"] is False
    assert third["prompt_basis"] == "submitted"
    assert third["should_prompt"] is True

    for entry_id in (first["id"], third["id"]):
        capsys.readouterr()
        feedback_utils.main([
            "--action", "dispose", "--workspace-root", str(feedback_store),
            "--id", entry_id, "--to", "processed",
        ])
        capsys.readouterr()

    capsys.readouterr()
    feedback_utils.main(["--action", "status", "--workspace-root", str(feedback_store)])
    status = json.loads(capsys.readouterr().out)
    assert status["open_count"] == 1
    assert status["count_since_submission"] == 3
    assert status["prompt_count"] == 3
    assert status["should_prompt"] is True


def test_mark_submitted_resets_and_stamps(feedback_store: Path, capsys):
    _record(feedback_store, "r1", 3, capsys)
    _record(feedback_store, "r2", 3, capsys)
    _record(feedback_store, "r3", 3, capsys)

    capsys.readouterr()
    feedback_utils.main([
        "--action", "mark-submitted", "--workspace-root", str(feedback_store),
    ])
    result = json.loads(capsys.readouterr().out)
    assert result["reset_from"] == 3
    assert result["submitted_at"] is not None

    index = feedback_utils.load_index(feedback_store)
    assert index["count_since_submission"] == 0
    assert index["submitted_at"] == result["submitted_at"]

    # status now below threshold again
    capsys.readouterr()
    feedback_utils.main([
        "--action", "status", "--workspace-root", str(feedback_store),
    ])
    status = json.loads(capsys.readouterr().out)
    assert status["should_prompt"] is False
    assert status["count_since_submission"] == 0
