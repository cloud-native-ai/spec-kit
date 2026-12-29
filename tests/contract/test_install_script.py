"""Contract tests for the repo-root bootstrap installer (install.sh).

Contract: install.sh is the single owner of cold-start install logic —
python resolution ladder, pip index pairing, intranet-first source fallback,
and the opt-in uv path. These tests pin the externally observable contract
with offline dry-runs only (--dry-run --no-probe; no network, no mutation):
help surface, intranet-first source ordering, index override precedence,
interpreter pinning, local/editable modes, and the uv-missing fast-fail.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
INSTALL_SH = REPO_ROOT / "install.sh"

pytestmark = pytest.mark.contract

GITLAB = "gitlab.alibaba-inc.com"
GITEE = "gitee.com"
GITHUB = "github.com"


def _run(args, *, env_extra=None, cwd=None):
    """Run install.sh in a hermetic-ish environment, offline dry-run style."""
    env = os.environ.copy()
    # Strip installer-relevant env so tests are deterministic regardless of
    # the machine the suite runs on.
    for var in ("PIP_INDEX_URL", "SPECIFY_PYTHON", "SPECIFY_INSTALLER"):
        env.pop(var, None)
    if env_extra:
        env.update(env_extra)
    return subprocess.run(
        ["bash", str(INSTALL_SH), *args],
        capture_output=True,
        text=True,
        timeout=120,
        env=env,
        cwd=str(cwd) if cwd else None,
        check=False,
    )


def test_script_exists_and_parses():
    assert INSTALL_SH.is_file(), "repo-root install.sh must exist"
    result = subprocess.run(
        ["bash", "-n", str(INSTALL_SH)], capture_output=True, text=True, timeout=30
    )
    assert result.returncode == 0, result.stderr


def test_help_documents_contract_surface():
    result = _run(["--help"])
    assert result.returncode == 0
    for flag in (
        "--python",
        "--index-url",
        "--source-url",
        "--local",
        "--uv",
        "--intranet-only",
        "--no-probe",
        "--dry-run",
    ):
        assert flag in result.stdout, f"--help must document {flag}"
    # Exit-code contract is part of the surface.
    assert "0 ok" in result.stdout and "2" in result.stdout


def test_dry_run_plan_lists_sources_intranet_first(tmp_path):
    result = _run(["--dry-run", "--no-probe"], cwd=tmp_path)
    assert result.returncode == 0, result.stderr
    out = result.stdout
    assert "==== install.sh plan (dry-run) ====" in out
    assert "would run:" in out
    # Intranet-first ordering: internal GitLab before both public mirrors.
    assert out.index(GITLAB) < out.index(GITEE) < out.index(GITHUB)
    # The pip install line always pins the probed index explicitly.
    assert "pip install" in out and "--index-url" in out
    # Post-install verification is part of the plan.
    assert "specify check" in out


def test_dry_run_intranet_only_drops_public_mirrors(tmp_path):
    result = _run(["--dry-run", "--no-probe", "--intranet-only"], cwd=tmp_path)
    assert result.returncode == 0, result.stderr
    assert GITLAB in result.stdout
    assert GITEE not in result.stdout
    assert GITHUB not in result.stdout


def test_index_url_flag_beats_env(tmp_path):
    result = _run(
        ["--dry-run", "--no-probe", "--index-url=http://flag.invalid/simple/"],
        env_extra={"PIP_INDEX_URL": "http://env.invalid/simple/"},
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    assert "http://flag.invalid/simple/" in result.stdout
    assert "http://env.invalid/simple/" not in result.stdout
    assert "flag --index-url" in result.stdout


def test_pip_index_url_env_is_respected(tmp_path):
    result = _run(
        ["--dry-run", "--no-probe"],
        env_extra={"PIP_INDEX_URL": "http://env.invalid/simple/"},
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    assert "http://env.invalid/simple/" in result.stdout
    assert "env PIP_INDEX_URL" in result.stdout


def test_python_flag_pins_interpreter(tmp_path):
    result = _run(["--dry-run", "--no-probe", "--python",
                  sys.executable], cwd=tmp_path)
    assert result.returncode == 0, result.stderr
    assert sys.executable in result.stdout


def test_python_flag_rejects_missing_interpreter():
    result = _run(["--python", "/nonexistent/python-xyz"])
    assert result.returncode == 2
    assert "not executable" in result.stderr


def test_local_mode_is_editable_install_of_repo_root(tmp_path):
    result = _run(["--dry-run", "--no-probe", "--local"], cwd=tmp_path)
    assert result.returncode == 0, result.stderr
    assert "pip install -e" in result.stdout
    assert str(REPO_ROOT) in result.stdout


def test_source_url_local_directory_installs_from_dir(tmp_path):
    checkout = tmp_path / "spec-kit-checkout"
    checkout.mkdir()
    (checkout /
     "pyproject.toml").write_text("[project]\nname = 'stub'\n", encoding="utf-8")
    result = _run(["--dry-run", "--no-probe", "--source-url",
                  str(checkout)], cwd=tmp_path)
    assert result.returncode == 0, result.stderr
    assert str(checkout) in result.stdout
    assert "pip install -e" not in result.stdout  # non-editable from a dir


def test_source_url_rejects_non_checkout_directory(tmp_path):
    empty = tmp_path / "not-a-checkout"
    empty.mkdir()
    result = _run(["--source-url", str(empty)])
    assert result.returncode == 2
    assert "pyproject.toml" in result.stderr


def _fake_pip_python(bin_dir, marker):
    """Fake interpreter whose pip aborts with uninstall-no-record-file until
    the --ignore-installed --no-deps repair install has run (marker file)."""
    py = bin_dir / "python"
    py.write_text(
        f"""#!{sys.executable}
import sys
from pathlib import Path

args = sys.argv[1:]
marker = Path({str(marker)!r})
if args[:1] == ["-c"]:
    sys.exit(0)
if args[:2] == ["-m", "pip"]:
    rest = " ".join(args[2:])
    if rest.startswith("--version"):
        print("pip 24.3.1")
        sys.exit(0)
    if rest.startswith("config get"):
        sys.exit(1)
    if rest.startswith("uninstall"):
        sys.exit(0)
    if rest.startswith("install"):
        if "--ignore-installed" in args:
            marker.write_text(" ".join(args), encoding="utf-8")
            sys.exit(0)
        sys.stderr.write(
            "error: uninstall-no-record-file\\n"
            "\\u00d7 Cannot uninstall typing_extensions 4.15.0\\n"
            "\\u2570\\u2500> The package's contents are unknown: "
            "no RECORD file was found for typing_extensions.\\n"
        )
        sys.exit(1)
sys.exit(0)
""",
        encoding="utf-8",
    )
    py.chmod(0o755)
    return py


def test_uninstall_no_record_retries_with_ignore_installed(tmp_path):
    """A RECORD-less preexisting package must not abort the install: the run
    is retried once with --ignore-installed (fresh install, no uninstall
    step) and succeeds without falling back to another source. The parsed
    package name must not carry pip's sentence-ending period."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    marker = tmp_path / "repaired"
    py = _fake_pip_python(bin_dir, marker)
    specify = bin_dir / "specify"
    specify.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    specify.chmod(0o755)
    result = _run(
        ["--python", str(py), "--no-probe",
         "--source-url", "git+https://example.invalid/x.git@master"],
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    retried = marker.read_text(encoding="utf-8")
    assert "--ignore-installed" in retried
    assert "no RECORD file was found for typing_extensions" in result.stderr
    assert "existing 'typing_extensions' has no RECORD file" in result.stderr
    assert "retrying with --ignore-installed" in result.stderr
    assert "gitee.com" not in result.stderr  # no cross-source fallback happened


@pytest.mark.skipif(shutil.which("uv") is not None, reason="uv present on this machine")
def test_uv_optin_fails_fast_when_uv_missing(tmp_path):
    """uv is an accelerator, never a bootstrap dependency: a machine without
    uv gets a hard exit 2 with guidance, even in dry-run."""
    result = _run(["--uv", "--dry-run", "--no-probe"], cwd=tmp_path)
    assert result.returncode == 2
    assert "uv" in result.stderr
    assert "never installs uv" in result.stderr


def test_local_and_source_url_are_mutually_exclusive(tmp_path):
    result = _run(["--local", "--source-url",
                  "git+https://example.invalid/x.git"])
    assert result.returncode == 2
    assert "mutually exclusive" in result.stderr


# ------------------------------------------------- upgrade-in-place ladder --
# specify has no self-update subcommand, so this installer doubles as the
# UPGRADE path (clean reinstall). The ladder must prefer the python of an
# existing specify over unrelated PATH pythons, else an upgrade from a random
# directory installs a duplicate into the wrong env.


def _fake_existing_install(base):
    """Create a fake venv-layout tool dir: <base>/bin/{specify,python}."""
    bin_dir = base / "bin"
    bin_dir.mkdir(parents=True)
    (bin_dir / "specify").write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    (bin_dir / "specify").chmod(0o755)
    (bin_dir / "python").symlink_to(sys.executable)
    return bin_dir


def test_upgrade_in_place_prefers_existing_specify_python(tmp_path):
    bin_dir = _fake_existing_install(tmp_path / "fakevenv")
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    result = _run(
        ["--dry-run", "--no-probe"],
        env_extra={"PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"},
        cwd=elsewhere,
    )
    assert result.returncode == 0, result.stderr
    assert str(bin_dir / "python") in result.stdout
    assert "upgrade-in-place" in result.stdout


def test_cwd_venv_beats_existing_specify(tmp_path):
    """Caller's cwd context wins over the existing installation: the fleet
    upgrade workflow cds into a project venv and expects THAT env."""
    bin_dir = _fake_existing_install(tmp_path / "fakevenv")
    project = tmp_path / "project"
    (project / ".venv" / "bin").mkdir(parents=True)
    (project / ".venv" / "bin" / "python").symlink_to(sys.executable)
    result = _run(
        ["--dry-run", "--no-probe"],
        env_extra={"PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"},
        cwd=project,
    )
    assert result.returncode == 0, result.stderr
    assert str(project / ".venv" / "bin" / "python") in result.stdout
    assert "cwd .venv" in result.stdout


def test_pinned_python_beats_existing_specify(tmp_path):
    bin_dir = _fake_existing_install(tmp_path / "fakevenv")
    result = _run(
        ["--dry-run", "--no-probe", "--python", sys.executable],
        env_extra={"PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"},
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    assert sys.executable in result.stdout
    assert "flag --python" in result.stdout


def test_help_documents_upgrade_semantics():
    result = _run(["--help"])
    assert result.returncode == 0
    assert "Upgrade semantics" in result.stdout
    assert "upgrade-in-place" in result.stdout


# ------------------------------------------------- console-script location --
# pip writes console scripts into the interpreter's sysconfig scripts dir.
# A symlinked interpreter (~/.local/bin/python3 -> Homebrew python) makes
# dirname(PY_BIN) differ from that dir: verification must follow sysconfig,
# and the same-env comparison must use real paths, or a successful install is
# reported as exit 5.


def _fake_python(bin_dir, body):
    py = bin_dir / "python"
    py.write_text(f"#!{sys.executable}\n{body}", encoding="utf-8")
    py.chmod(0o755)
    return py


def test_verify_follows_interpreter_sysconfig_scripts_dir(tmp_path):
    """A python whose sysconfig scripts dir differs from dirname(PY_BIN) must
    be verified at the sysconfig dir, where pip actually writes the script."""
    bin_dir = tmp_path / "link-bin"
    bin_dir.mkdir()
    scripts_dir = tmp_path / "real-scripts"
    scripts_dir.mkdir()
    py = _fake_python(bin_dir, f"""
import sys

args = sys.argv[1:]
if args[:1] == ["-c"]:
    if "sysconfig" in (args[1] if len(args) > 1 else ""):
        print({str(scripts_dir)!r})
    sys.exit(0)
if args[:2] == ["-m", "pip"]:
    rest = " ".join(args[2:])
    if rest.startswith("--version"):
        print("pip 24.3.1")
    elif rest.startswith("config get"):
        sys.exit(1)
    elif rest.startswith("show"):
        print("Version: 0.0.0")
    sys.exit(0)
sys.exit(0)
""")
    specify = scripts_dir / "specify"
    specify.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    specify.chmod(0o755)
    result = _run(
        ["--python", str(py), "--no-probe",
         "--source-url", "git+https://example.invalid/x.git@master"],
        env_extra={"PATH": f"{scripts_dir}{os.pathsep}{os.environ['PATH']}"},
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    assert f"Done. Binary: {specify}" in result.stderr
    # The existing specify sits in the real scripts dir: same environment.
    assert "different environment" not in result.stderr


def test_pep668_flag_is_passed_to_uninstall_too(tmp_path):
    """Clean reinstall must uninstall with --break-system-packages: without
    it an externally managed python refuses the uninstall, the old dist
    survives, and the @branch install silently no-ops as already satisfied."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    log = tmp_path / "pip-calls.log"
    py = _fake_python(bin_dir, f"""
import sys
from pathlib import Path

args = sys.argv[1:]
if args[:1] == ["-c"]:
    sys.exit(0)
if args[:2] == ["-m", "pip"]:
    rest = args[2:]
    joined = " ".join(rest)
    if rest[:1] == ["--version"]:
        print("pip 24.3.1")
        sys.exit(0)
    if rest[:2] == ["config", "get"]:
        sys.exit(1)
    if rest[:1] == ["install"] and "--help" in rest:
        print("  --break-system-packages  Allow pip to modify an "
              "EXTERNALLY-MANAGED Python")
        sys.exit(0)
    with open({str(log)!r}, "a", encoding="utf-8") as fh:
        fh.write(joined + "\\n")
    if rest[:1] == ["show"]:
        print("Version: 0.0.0")
    sys.exit(0)
sys.exit(0)
""")
    specify = bin_dir / "specify"
    specify.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    specify.chmod(0o755)
    result = _run(
        ["--python", str(py), "--no-probe",
         "--source-url", "git+https://example.invalid/x.git@master"],
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    calls = log.read_text(encoding="utf-8").splitlines()
    uninstalls = [c for c in calls if c.startswith("uninstall")]
    installs = [c for c in calls if c.startswith("install")]
    assert uninstalls, calls
    assert "--break-system-packages" in uninstalls[0], uninstalls[0]
    assert "specify-cli" in uninstalls[0]
    assert installs and all("--break-system-packages" in c for c in installs)


def test_host_pythonpath_never_reaches_pip_or_verification(tmp_path):
    """A host PYTHONPATH can shadow the target venv's packages (e.g. a shared
    lib dir vendoring a stale typing_extensions) and fail `specify check` even
    though the installation is complete. The installer must judge only the
    target environment: no child it spawns may inherit the caller's PYTHONPATH.
    """
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    log = tmp_path / "env.log"
    py = _fake_python(bin_dir, f"""
import os, sys

args = sys.argv[1:]
with open({str(log)!r}, "a", encoding="utf-8") as fh:
    fh.write("python " + " ".join(args[:3]) + " | PYTHONPATH="
             + repr(os.environ.get("PYTHONPATH")) + "\\n")
if args[:1] == ["-c"]:
    sys.exit(0)
if args[:2] == ["-m", "pip"]:
    rest = args[2:]
    if rest[:1] == ["--version"]:
        print("pip 24.3.1")
        sys.exit(0)
    if rest[:2] == ["config", "get"]:
        sys.exit(1)
    if rest[:1] == ["install"] and "--help" in rest:
        sys.exit(0)
    if rest[:1] == ["show"]:
        print("Version: 0.0.0")
    sys.exit(0)
sys.exit(0)
""")
    specify = bin_dir / "specify"
    specify.write_text(
        "#!/bin/sh\n"
        f"printf 'specify %s | PYTHONPATH=%s\\n' \"$*\" \"${{PYTHONPATH-<unset>}}\" >> {str(log)!r}\n"
        "exit 0\n",
        encoding="utf-8",
    )
    specify.chmod(0o755)
    shadow = str(tmp_path / "shadow-lib")
    result = _run(
        ["--python", str(py), "--no-probe",
         "--source-url", "git+https://example.invalid/x.git@master"],
        env_extra={"PYTHONPATH": shadow},
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    lines = log.read_text(encoding="utf-8").splitlines()
    assert any(line.startswith("python") for line in lines), lines
    assert any(line.startswith("specify check") for line in lines), lines
    leaked = [line for line in lines if shadow in line]
    assert not leaked, f"host PYTHONPATH leaked into installer children: {leaked}"
