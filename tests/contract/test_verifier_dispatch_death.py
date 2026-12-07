"""Contract test — verifier-dispatch death (Feature 119, US2 / FR-009…FR-013, FR-022).

Owner text: `skills/external/sdd-loop-driver/references/stage-prompts.md` § Independent
Verification (the paragraph authored at T014). Fixtures: `tests/fixtures/verifier-dispatch/`
(T012). Clause map: `contracts/verifier-dispatch-death.contract.md` C-301…C-313.

Two reading families are pinned here and nowhere else:

1. **Declaration readings** — the paragraph exists, declares the two death readings
   (wall-clock cap inside 10–15 minutes; N a positive integer), states the four
   event-model declarations once, points at the U5 stop actions (stalled spine +
   four-element handoff; no retry consumed; no Registry transition), carries the
   no-kill ban, the fallback base literal with its two owner pointers, the
   `row_type: verifier-dispatch` carrier and the `not_evaluated` literal, keeps the
   four existing conditions verbatim, and its unique marker appears once across
   every driver reference.
2. **Derivation readings** — the seeded event streams are judged *with the values
   parsed out of that paragraph*: death cause, the 1/2 fallback rate and the
   `not_evaluated` zero-denominator literal are recomputed, never hardcoded here.

The containment leg (SC-003 / C-305) pins the call face as the **signal-sending
form** — `kill` with a non-zero signal, `SIGKILL`/`SIGTERM` tokens, a `terminate(`
call form — and scans every `.md` file under the driver's `references/` tree. The
existing `kill -0` liveness probes (signal 0 sends nothing) are excluded by the
signal-0 rule, the ban sentence itself is located by its ban assertion and
asserted signal-form-free, and a synthetic signal-sending sample proves the
scanner can go red. This is a reading, never a token count.
"""

import json
import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
REFERENCES = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "references"
STAGE_PROMPTS = REFERENCES / "stage-prompts.md"
FIXTURES = REPO_ROOT / "tests" / "fixtures" / "verifier-dispatch"

pytestmark = pytest.mark.contract

UNIQUE_MARKER = "验证器派发判死读数（119）"

#: The ban sentence, located by its own assertion (C-305): the sentence must exist and
#: must itself be signal-form-free.
BAN_SENTENCE = "MUST NOT 向验证器进程发出任何 kill/terminate 信号"

EXISTING_CONDITIONS = (
    "1. **哨兵（必要条件）**：本次阶段输出的最后一行是 `<STAGE>-DONE`。日志正文中出现的历史回显不算——只认本次输出末尾。",
    "2. **产物核验（充分条件之一）**：`git log` 出现该阶段的新增提交；",
    "3. **纪律合规抽查（充分条件之二）**：第②段的执行要求未被违反——脏文件未被提交/还原、无未授权 push、假设已记录。",
    "4. **Wrap-up 记账核验（记账条件）**：按该阶段的命令身份（`/speckit.<stage>`）或对应技能身份（`skill:<name>`），在 `session/` 找到 run-determination 记录、",
)


# --------------------------------------------------------------------------- #
# extraction helpers
# --------------------------------------------------------------------------- #

def _text(path):
    assert path.is_file(), "missing: %s" % path
    return path.read_text(encoding="utf-8")


def _independent_verification():
    text = _text(STAGE_PROMPTS)
    start = re.search(r"(?m)^##\s+Independent Verification[^\n]*$", text)
    assert start, "§ Independent Verification is missing from stage-prompts.md"
    tail = text[start.end():]
    nxt = re.search(r"(?m)^##\s+", tail)
    return tail[: nxt.start()] if nxt else tail


def _references_corpus():
    files = sorted(path for path in REFERENCES.rglob("*.md") if path.is_file())
    assert len(files) >= 10, "the references corpus collapsed: %r" % [str(p) for p in files]
    return files


def _paragraph_values(section):
    """The cap (minutes) and N parsed out of the paragraph — the only source used below."""
    cap_match = re.search(r"墙钟上限[^\d\n]*(\d+)\s*分钟", section)
    assert cap_match, "the paragraph declares no wall-clock cap in minutes"
    cap = int(cap_match.group(1))
    n_match = re.search(r"连续\s*\*{0,2}(\d+)\*{0,2}\s*个验证器事件", section)
    assert n_match, "the paragraph declares no N consecutive-events reading"
    n = int(n_match.group(1))
    return cap, n


# --------------------------------------------------------------------------- #
# 1. declaration readings (C-301, C-302, C-303, C-304, C-306, C-307, C-309,
#    C-310, C-311 and the C-312-adjacent marker guard)
# --------------------------------------------------------------------------- #

def test_the_paragraph_declares_the_two_readings_inside_their_ranges():
    section = _independent_verification()
    assert UNIQUE_MARKER in section, "the new paragraph carries no unique marker"
    cap, n = _paragraph_values(section)
    assert 10 <= cap <= 15, "the wall-clock cap %r is outside 10–15 minutes" % cap
    assert n > 0, "N must be a positive integer"
    assert section.count("%d 分钟" % cap) == 1, "the cap value is declared exactly once"
    requests = []
    for path in sorted(FIXTURES.glob("*.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        requests.extend(d.get("requested_wall_clock")
                        for d in payload.get("dispatches", []))
    assert requests, "the fixtures carry no dispatch to cross-check"
    assert all(value == cap for value in requests), (
        "a fixture requests a wall-clock cap the paragraph does not declare: %r vs %r"
        % (sorted(set(requests)), cap))


def test_the_four_event_model_declarations_appear_once_each():
    section = _independent_verification()
    for declaration in ("验证器事件单位", "verdict 事件定义", "事件流来源", "墙钟的起点"):
        assert section.count(declaration) == 1, (
            "%r must be declared exactly once in the paragraph" % declaration)
    # The declarations are used to interpret the seeded streams: every fixture event
    # carries exactly the three event fields the model names (sequence, verdict marker,
    # offset from the wall-clock start).
    for path in sorted(FIXTURES.glob("*.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        for dispatch in payload.get("dispatches", []):
            assert "wall_clock_start" in dispatch, "a dispatch lacks the wall-clock start"
            for event in dispatch["events"]:
                assert set(event) == {"seq", "verdict", "offset_minutes"}, event


def test_the_paragraph_keeps_scope_stop_actions_and_the_no_kill_ban():
    section = _independent_verification()
    assert "只作用于验证器子派发" in section
    assert "watch-model" in section or "watcher 判定" in section
    assert "watcher 判定/退出码" in section
    assert "逐字不变" in section, "the unchanged-scope statement is missing"
    assert "U5 停环动作" in section
    assert "stalled" in section and "四要素上送件" in section
    assert "MUST NOT 消耗阶段重试计数" in section
    assert "MUST NOT 新增 Registry 转态" in section
    assert BAN_SENTENCE in section
    assert "driver-u4" in section and "host-no-subagent" in section
    assert "先到者为序" in section
    assert "MUST NOT 被判死" in section


def test_the_fallback_literal_and_owner_pointers_are_present():
    section = _independent_verification()
    assert "validated: direct re-read" in section
    assert "skills/internal/analyze-artifacts/references/validation-and-report.md" in section
    assert "§ 5.5" in section
    assert "skills/internal/review-sdd-process/SKILL.md" in section
    assert "§ 5" in section
    assert "`cause`" in section
    assert "`wall-clock`" in section and "`no-progress`" in section and "`na`" in section
    assert "owner" in section.lower()


def test_the_dispatch_row_carrier_is_declared():
    section = _independent_verification()
    assert "row_type: verifier-dispatch" in section
    assert "test-evidence/<stage>.jsonl" in section
    for field_name in ("墙钟上限", "墙钟起点", "经过时间", "事件数", "结果", "原因",
                       "证据指针"):
        assert field_name in section, "carrier field %r is missing" % field_name
    assert "`verdict` / `dead`" in section
    assert "not_evaluated" in section


def test_the_four_existing_conditions_stay_verbatim():
    section = _independent_verification()
    for condition in EXISTING_CONDITIONS:
        assert condition in section, "an existing condition moved or was reworded: %r" % condition[:40]


def test_the_unique_marker_appears_once_across_the_driver_references():
    total = 0
    for path in _references_corpus():
        total += path.read_text(encoding="utf-8").count(UNIQUE_MARKER)
    assert total == 1, "the paragraph marker is scattered across the references (%d hits)" % total


# --------------------------------------------------------------------------- #
# 2. derivation readings (C-307, C-310): the seeded streams judged with the
#    paragraph's own declared values
# --------------------------------------------------------------------------- #

def _derive(payload, cap, n):
    """Per-dispatch death readings recomputed from the event model, never from `cause`."""
    readings = []
    for dispatch in payload["dispatches"]:
        events = dispatch["events"]
        verdict_offsets = [e["offset_minutes"] for e in events if e["verdict"]]
        verdict_at_or_before_cap = any(offset <= cap for offset in verdict_offsets)
        if verdict_offsets:
            last_verdict_seq = max(e["seq"] for e in events if e["verdict"])
        else:
            last_verdict_seq = 0
        consecutive = sum(1 for e in events
                          if e["seq"] > last_verdict_seq and not e["verdict"])
        wall_dead = dispatch["elapsed"] >= cap and not verdict_at_or_before_cap
        no_progress_dead = consecutive >= n and not wall_dead
        if wall_dead:
            readings.append("dead:wall-clock")
        elif no_progress_dead:
            readings.append("dead:no-progress")
        else:
            readings.append("verdict")
    return readings


def _rate(readings):
    dead = sum(1 for reading in readings if reading.startswith("dead:"))
    if not readings:
        return "not_evaluated"
    return "%d/%d" % (dead, len(readings))


def _load(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def test_wall_clock_exceeded_stream_derives_death_and_rate_from_the_paragraph():
    cap, n = _paragraph_values(_independent_verification())
    payload = _load("wall-clock-exceeded.json")
    readings = _derive(payload, cap, n)
    assert readings == ["dead:wall-clock", "verdict"], readings
    assert _rate(readings) == "1/2"
    dead = payload["dispatches"][0]
    assert dead["outcome"] == "dead" and dead["cause"] == "wall-clock"
    assert dead["fallback"] == "validated: direct re-read"
    alive = payload["dispatches"][1]
    assert alive["outcome"] == "verdict" and alive["cause"] == "na"


def test_no_progress_stream_derives_death_by_consecutive_events():
    cap, n = _paragraph_values(_independent_verification())
    payload = _load("no-progress.json")
    readings = _derive(payload, cap, n)
    assert readings == ["dead:no-progress", "verdict"], readings
    assert _rate(readings) == "1/2"
    dead = payload["dispatches"][0]
    assert dead["events_since_verdict"] >= n, (
        "the seeded stream must demonstrate the paragraph's N=%d reading" % n)
    assert dead["cause"] == "no-progress"


def test_boundary_verdict_precedes_the_wall_clock_death():
    cap, n = _paragraph_values(_independent_verification())
    payload = _load("boundary-verdict.json")
    readings = _derive(payload, cap, n)
    assert readings == ["verdict", "dead:wall-clock"], readings
    assert _rate(readings) == "1/2"
    boundary = payload["dispatches"][0]
    assert boundary["elapsed"] == cap, "the boundary fixture must sit exactly at the cap"
    assert boundary["outcome"] == "verdict"


def test_zero_dispatches_reads_not_evaluated():
    assert _rate([]) == "not_evaluated"
    payload = _load("zero-dispatches.json")
    assert payload["dispatches"] == []
    cap, n = _paragraph_values(_independent_verification())
    assert _rate(_derive(payload, cap, n)) == "not_evaluated"


# --------------------------------------------------------------------------- #
# 3. containment (C-305 / SC-003): the call face is the signal-sending form
# --------------------------------------------------------------------------- #

def _signal_hits(text):
    """Signal-sending call faces in `text`: kill with a non-zero signal / a bare
    kill with a pid-shaped operand (implicit SIGTERM) / SIGKILL / SIGTERM /
    `terminate(` / pkill / killall. `kill -0` (signal 0) sends nothing and is
    never a hit; prose without a pid-shaped operand is never a hit."""
    hits = []
    for match in re.finditer(r"\bkill\b", text):
        tail = text[match.end():]
        flagged = False
        # `kill -<signal>` / `kill -s <signal>`: a non-zero signal sends a signal.
        signal_match = re.match(r"\s+-s\s+(\S+)", tail) or re.match(r"\s+-(\S+)", tail)
        if signal_match:
            signal = signal_match.group(1).lstrip("-")
            if signal not in ("0", "SIG0") and not signal.startswith("0"):
                flagged = True
        else:
            # Bare `kill <pid-shaped>`: an implicit SIGTERM call form.
            operand = re.match(r"\s+(?:%[*\d]+|\$\{?\w+\}?|\d+|<pid>)", tail)
            if operand:
                flagged = True
        if flagged:
            hits.append(text[match.start():match.start() + 40])
    for pattern in (r"\bSIGKILL\b", r"\bSIGTERM\b", r"\bterminate\s*\(", r"\b(?:pkill|killall)\b"):
        for match in re.finditer(pattern, text):
            hits.append(text[match.start():match.start() + 40])
    return hits


def test_the_scanner_catches_synthetic_signal_sending_samples():
    """Negative control: the scanner can go red (a token count could not prove this)."""
    for sample in ("kill -TERM 12345", "kill -9 4242", "kill 12345", "kill -s SIGTERM $PID",
                   "SIGKILL the runner", "proc.terminate()", "pkill -f stage-runner",
                   "killall python"):
        assert _signal_hits(sample), "the scanner missed the signal-sending sample %r" % sample
    for harmless in ("kill -0 12345", "不 kill 进程", "kill/terminate 信号",
                     "no signal is ever sent"):
        assert not _signal_hits(harmless), "a harmless form was flagged: %r" % harmless


def test_no_signal_sending_call_face_exists_in_the_driver_references():
    """Inclusion reading (SC-003): zero signal-form hits over the whole corpus.

    The ban sentence itself is located by its own assertion and must be
    signal-form-free; the pre-existing `kill -0` liveness probes send nothing and
    are excluded by the signal-0 rule built into the scanner.
    """
    ban_lines = 0
    hits = []
    for path in _references_corpus():
        for number, line in enumerate(_text(path).splitlines(), 1):
            if BAN_SENTENCE in line:
                ban_lines += 1
                assert not _signal_hits(line), (
                    "the ban sentence is not signal-form-free: %s:%d" % (path.name, number))
                continue
            for hit in _signal_hits(line):
                hits.append("%s:%d: %s" % (path.name, number, hit))
    assert ban_lines >= 1, "the ban sentence is missing from the corpus"
    assert hits == [], "signal-sending call faces found in the driver references: %r" % hits