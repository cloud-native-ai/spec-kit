"""Contract guards for the skill-delegation owner page and boundary wiring (C-01…C-31).

Pinned test-function inventory: C-55 owner module (11 functions). Red-first: on the
implement-entry tree the owner page is absent; every test fails naming the missing subject
rather than on an import, syntax or fixture error.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/skill-delegation-definitions.md"
OWNER = REPO_ROOT / OWNER_REL
OWNER_MIRROR = REPO_ROOT / ".specify" / OWNER_REL
SUBAGENT_REL = "shared/definitions/subagent-definitions.md"
SUBAGENT = REPO_ROOT / SUBAGENT_REL
RUN_AGENT_REL = "skills/internal/run-agent/SKILL.md"
RUN_AGENT = REPO_ROOT / RUN_AGENT_REL
SUPERAGENT_REL = "shared/definitions/superagent-definitions.md"
PRE_ACTION_REL = "shared/definitions/pre-action-structure-review-definitions.md"

READ_ONLY_OWNER_HASHES = {
    "shared/definitions/superagent-definitions.md":
        "b5c9cf5b14fd2644371af20025c73141694cb526055a1eb49bdb82f0758628d9",
    "shared/definitions/skill-reference-definitions.md":
        "379a9a82f2601e1ec77a1b8274ca5f50055d3491cb9f93149d0ecae77a2867cb",
    "shared/definitions/surface-interface-definitions.md":
        "ad3dca3586071a03d9b10d050e8b17659be3d0659fae9c4b4035fd65a6bcc739",
    "shared/definitions/stateful-skill-definitions.md":
        "ab5a496ba5bceca7fec041b58471c263e0ace537ddf72cfcccaf0c5742c767b9",
    # 138 Agent Support Rebalance updated render-mode / supported CLI examples; re-measured (2026-12-24)
    "shared/definitions/agent-definitions.md":
        "efa8c9e3b44faef25fc57a461c12a10e65e0131b2d32fba9f669c2ec79c67e64",
    "shared/workflow/feedback-step.md":
        "ed654053e5a2f9bfa356dc0ef96d11186e9c1e9da3e81eb71dfef3f3101817f8",
    "shared/workflow/artifact-commit-step.md":
        "23d7b067410e3e65edea410b8cec19c1a0f3be50777543229a899b11f0e46286",
    # stage-prompts re-measured 2026-12-23 (126 driver analyze wiring pointer)
    "skills/external/sdd-loop-driver/references/stage-prompts.md":
        "ee0447796782b0882341362106127b545a09f28ebe1b178b5288f2f1264cc0d7",
    "shared/definitions/pre-action-structure-review-definitions.md":
        "284162a4d052192658ab660719dbd2145c985bceffa9e3ded3ba59eb0e43bdbd",
}

READ_ONLY_OWNER_DOCS = (
    "shared/definitions/superagent-definitions.md",
    "shared/definitions/skill-reference-definitions.md",
    "shared/definitions/surface-interface-definitions.md",
    "shared/definitions/stateful-skill-definitions.md",
    "shared/definitions/agent-definitions.md",
    "shared/workflow/feedback-step.md",
    "shared/workflow/artifact-commit-step.md",
    "skills/external/sdd-loop-driver/references/stage-prompts.md",
    "shared/definitions/pre-action-structure-review-definitions.md",
)

CLOSED_SET_TOKENS = (
    "isolated-subagent",
    "inline-session",
    "session-bound-context",
    "no-isolated-carrier",
    "interactive-continuity",
    "delegation-cycle",
    "delegation-depth-exceeded",
)

BANNED_CLIENT_NEUTRALITY = (
    re.compile(r"\bFeature\s+\d{3}\b"),
    re.compile(r"\.specify/specs/\d{3}-"),
    re.compile(r"\.specify/features/\d{3}"),
    re.compile(r"\b(?:req|requirement)\s+\d{3}\b", re.IGNORECASE),
)

THREE_BANS = (
    "MUST NOT reference any driver/loop skill",
    "MUST NOT instruct the subagent to load any skill",
    "MUST NOT contain loop logic",
)


def _read(path: Path) -> str:
    rel = path.relative_to(REPO_ROOT).as_posix()
    assert path.is_file(), f"missing subject: {rel}"
    return path.read_text(encoding="utf-8")


def _owner_text() -> str:
    return _read(OWNER)


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def _require_patterns(text: str, patterns, label: str) -> None:
    haystack = _norm(text)
    missing = [
        name for name, pattern in patterns
        if not re.search(pattern, haystack, re.IGNORECASE)
    ]
    assert not missing, f"{label}: missing required content: {missing}"


def _require_sentence(norm: str, terms, label: str) -> None:
    sentences = re.split(r"(?<=[.!?。！？])\s*", norm)
    for sentence in sentences:
        if all(re.search(term, sentence, re.IGNORECASE) for term in terms):
            return
    assert False, f"{label}: no sentence carries all of {terms!r}"


def _table_rows(text: str):
    lines = text.splitlines()
    rows = []
    for index, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        if index + 1 < len(lines) and re.match(
            r"^\|?\s*:?-{2,}", lines[index + 1].strip()
        ):
            continue
        if re.fullmatch(r"\|[\s:|-]+\|?", stripped):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) >= 2:
            rows.append((index + 1, cells, stripped))
    return rows


def test_owner_doc_exists_sections_and_single_definition_point():
    assert OWNER.is_file(), f"missing subject: {OWNER_REL}"
    assert OWNER_MIRROR.is_file(), f"missing mirror: .specify/{OWNER_REL}"
    assert OWNER_MIRROR.read_bytes() == OWNER.read_bytes(), (
        "owner page mirror is not byte-identical to the framework source"
    )
    text = _owner_text()
    head = text[:2500].lower()
    assert "single source of truth" in head, (
        "owner page header does not declare itself the single source of truth"
    )
    assert "skill-to-skill delegation" in head or "skill delegation" in head, (
        "owner page header does not name the owned concept"
    )
    _require_patterns(text, [
        ("definition", r"skill-to-skill delegation|技能委派"),
        ("responsibility", r"responsib|责任"),
        ("boundary table", r"boundar|边界"),
        ("isolated form", r"isolated-subagent"),
        ("inline form", r"inline-session"),
        ("input", r"input|输入"),
        ("output", r"output|输出"),
        ("recursion/nesting", r"recurs|递归|nest|嵌套"),
        ("declaration", r"delegation declaration|declaration|声明"),
        ("read-only check", r"read-only|只读|checker|检查器"),
        ("post-processing", r"post[- ]?processing|后处理"),
        ("non-owned facts", r"does not own|non[- ]owned|not own|不拥有|不拥有的事实"),
    ], "owner page")
    owner_pointers = (
        "superagent-definitions.md",
        "subagent-definitions.md",
        "skill-reference-definitions.md",
        "surface-interface-definitions.md",
        "stateful-skill-definitions.md",
        "agent-definitions.md",
        "feedback-step.md",
        "artifact-commit-step.md",
        "stage-prompts.md",
        "nested-invocation.md",
        "objective-analysis-gate.md",
        "pre-action-structure-review-definitions.md",
        "user-facing-output.md",
        "decision-definitions.md",
        "mechanism-policy-definitions.md",
        "fast-fail.md",
        "confirmation-gates.md",
        "probe-definitions.md",
    )
    missing = [name for name in owner_pointers if name not in text]
    assert not missing, f"owner page does not point at owner documents: {missing}"
    hits = [
        match.group(0)
        for pattern in BANNED_CLIENT_NEUTRALITY
        for match in pattern.finditer(text)
    ]
    assert hits == [], f"owner page is not client-neutral: {hits}"

    for path in sorted((REPO_ROOT / "shared" / "definitions").glob("*.md")):
        if path.resolve() == OWNER.resolve():
            continue
        other = path.read_text(encoding="utf-8")
        assert not re.search(
            r"single source of truth[^\n]{0,120}(skill[- ]to[- ]skill delegation|skill delegation)",
            other,
            re.IGNORECASE,
        ), f"second skill-delegation definition point declared in {path.relative_to(REPO_ROOT)}"


def test_boundary_table_rows_and_owner_pointers():
    text = _owner_text()
    rows = _table_rows(text)
    assert len(rows) >= 12, (
        f"boundary table must carry at least 12 data rows; found {len(rows)} table rows total"
    )

    concepts = [
        ("command->skill delegation", lambda row: (
            "surface-interface-definitions.md" in row
            and re.search(r"skill delegation|delegation|命令", row, re.IGNORECASE)
        )),
        ("superagent->subagent role edge", lambda row: (
            "superagent-definitions.md" in row
            and re.search(r"subagent|角色边|role edge", row, re.IGNORECASE)
        )),
        ("isolated-subagent form", lambda row: "isolated-subagent" in row),
        ("inline-session form", lambda row: "inline-session" in row),
        ("reading reference", lambda row: (
            re.search(r"阅读|reading", row, re.IGNORECASE)
            and re.search(r"技能|skill", row, re.IGNORECASE)
        )),
        ("team/seat dispatch incl. run-agent", lambda row: (
            "run-agent" in row
            and re.search(r"团队|team|席位|seat", row, re.IGNORECASE)
        )),
        ("soft handoff", lambda row: bool(re.search(r"handoff|交接", row, re.IGNORECASE))),
        ("run-skills / runner fallback", lambda row: "run-skills" in row),
        ("same-author detection delegation", lambda row: "objective-analysis-gate.md" in row),
        ("nested SDD", lambda row: "nested-invocation.md" in row),
        ("plain pointer", lambda row: bool(
            re.search(r"普通|plain|ordinary|documentation pointer|文档指针", row, re.IGNORECASE)
            and re.search(r"指针|pointer", row, re.IGNORECASE)
        )),
        ("pre-action structure-review record class", lambda row: (
            "pre-action-structure-review" in row
        )),
    ]
    verdict = re.compile(r"(?i)\b(yes|no|y|n)\b|是|否|非|属于")
    pointer_like = re.compile(
        r"\.md\b|SKILL\.md|\bowner\b|this owner|本\s*owner|本页|被引用技能",
        re.IGNORECASE,
    )
    for label, predicate in concepts:
        matches = [row for row in rows if predicate(row[2])]
        assert matches, f"boundary table missing concept row: {label}"
        ok = False
        for _line, cells, raw in matches:
            if len(cells) < 4:
                continue
            if not verdict.search(cells[1]):
                continue
            if not cells[2].strip():
                continue
            if not pointer_like.search(cells[-1]):
                continue
            ok = True
            break
        assert ok, (
            f"boundary row for {label} must carry verdict, decidable criterion and owner pointer"
        )


def test_existing_owner_docs_untouched_and_no_second_definition():
    assert OWNER.is_file(), f"missing subject: {OWNER_REL}"
    for rel, expected in READ_ONLY_OWNER_HASHES.items():
        path = REPO_ROOT / rel
        assert path.is_file(), f"read-only owner missing: {rel}"
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        assert actual == expected, (
            f"read-only owner changed relative to feature base: {rel} "
            f"({actual} != {expected})"
        )
    for rel in READ_ONLY_OWNER_DOCS:
        text = (REPO_ROOT / rel).read_text(encoding="utf-8")
        for token in CLOSED_SET_TOKENS:
            assert token not in text, (
                f"closed-set token {token!r} restated in read-only owner {rel}"
            )
    subagent = _norm(_read(SUBAGENT))
    for ban in THREE_BANS:
        assert ban in subagent, f"original anti-nesting ban lost from subagent-definitions: {ban}"
    run_agent = _norm(_read(RUN_AGENT))
    for ban in THREE_BANS:
        assert ban in run_agent, f"original anti-nesting ban lost from run-agent/SKILL.md: {ban}"


def test_form_selection_matrix_rows_pinned():
    text = _owner_text()
    norm = _norm(text)
    assert "isolated-subagent" in text, "owner page omits isolated-subagent"
    assert "inline-session" in text, "owner page omits inline-session"
    _require_patterns(text, [
        ("default selection", r"(default|默认|usually|通常)[^\n]{0,400}isolated-subagent"
                              r"|isolated-subagent[^\n]{0,400}(default|默认|usually|通常)"),
        ("bounded payload", r"bounded|有界"),
        ("legal isolated carrier", r"carrier|承载"),
        ("case-sensitive", r"case[- ]sensitive|大小写敏感"),
        ("non-extensible closed set", r"(must not|may not|cannot|不得|禁止|不可)[^\n]{0,120}"
                                      r"(extend|扩展)|not extensible|不可扩展"),
        ("no third/implicit form", r"(must not|may not|cannot|不得|禁止|不可)[^\n]{0,120}"
                                   r"(third|第三|implicit|隐含)"),
        ("equivalence face: semantic contract", r"semantic contract|语义合同|语义定义"),
        ("equivalence face: input/output obligation", r"input.{0,40}output|输入.{0,20}输出"),
        ("equivalence face: identity/ownership", r"identity|身份|ownership|归属"),
        ("equivalence face: failure propagation", r"failure|失败|异常"),
        ("equivalence face: declaration/dynamic trigger", r"dynamic|动态|declaration|声明"),
        ("equivalence face: post-processing responsibility", r"post[- ]?processing|后处理"),
        ("difference: context inheritance", r"independent context|独立上下文|"
                                           r"shared.*session context|共享当前会话"),
        ("difference: permission/write scope", r"permission|权限"),
        ("difference: write scope", r"write (scope|domain)|写范围|写域"),
        ("difference: visibility", r"visibility|可见性"),
        ("difference: failure return channel", r"failure (return|channel)|失败回传|Termination"),
        ("difference: accounting identity", r"accounting identity|记账身份|unit_id"),
        ("difference: concurrency", r"concurrency|并发"),
        ("difference: nesting constraint", r"nesting constraint|嵌套约束|role edge chain|角色边链"),
        ("isolated context value", r"独立上下文|independent context"),
        ("shared session context value", r"共享当前会话|shared (current )?session|共享.*上下文"),
        ("isolated termination/uplink", r"Termination"),
        ("inline direct return fail-closed", r"fail[- ]closed|直接返回|direct return"),
        ("inline strictly serial", r"strictly serial|严格串行"),
        ("isolated concurrency process carrier", r"\bN\s*[≥>=]\s*2\b|fork|subprocess"),
        ("inline in-session chain", r"in-session chain|会话内链"),
    ], "form selection matrix")
    assert "session-bound-context" in norm and "no-isolated-carrier" in norm \
        and "interactive-continuity" in norm


def test_inline_reason_closed_set_and_illegal_rejection():
    text = _owner_text()
    norm = _norm(text)
    for token in ("session-bound-context", "no-isolated-carrier", "interactive-continuity"):
        assert token in text, f"owner page omits closed inline reason {token}"
    _require_patterns(text, [
        ("illegal inline reason name", r"illegal inline reason|非法内联理由"),
        ("rejection of convenience", r"省事|expedien|convenien"),
        ("rejection of faster", r"更快|faster"),
        ("rejection of simpler", r"简单|simpler|easier"),
        ("rejection of cost", r"成本|cost"),
        ("no silent downgrade", r"silent(ly)? downgrade|静默降级"),
        ("recording reason code", r"record|记录"),
        ("synchronous session execution", r"synchronous|同步"),
        ("same agent/session", r"same (agent|session)|当前\s*(agent|会话|session)"),
        ("no independent context", r"no independent context|无独立上下文"),
        ("strictly serial", r"strictly serial|严格串行"),
        ("not a concurrency carrier", r"never (count|counted)|永不计|不计入并发"),
        ("must not host N>=2 or SDD", r"(must not|cannot|不得|不能)[^\n]{0,200}"
                                      r"(N\s*[≥>=]\s*2|SDD)"),
        ("must not fabricate dispatch edge/settlement/harness",
         r"(must not|cannot|不得|禁止)[^\n]{0,200}(fabricat|伪造)"),
        ("re-decidable", r"re-?decid|re-?check|reviewable|重新判定|复核"),
        ("closed sets not extensible", r"(must not|may not|cannot|不得|禁止)[^\n]{0,120}"
                                       r"(extend|扩展)|not extensible|不可扩展"),
    ], "inline reason rules")
    _require_sentence(
        norm,
        [r"no-isolated-carrier", r"probe|探针|capability reading|宿主能力读数"],
        "no-isolated-carrier evidence basis",
    )


def test_input_payload_fields_map_to_existing_envelopes():
    text = _owner_text()
    rows = _table_rows(text)
    field_rows = [
        ("target skill reference", [r"target", r"目标"],
         r"skill-reference-definitions\.md|normaliz|归一化"),
        ("bounded responsibility", [r"bounded|有界|responsibility|职责|task|任务"], r".+"),
        ("authoritative docs/brief", [r"authoritative|权威|brief|简报|background|背景"], r".+"),
        ("params/context", [r"param|参数|context|上下文"], r".+"),
        ("caller/chain identity", [r"caller|调用者|chain|链|identity|身份"], r".+"),
        ("write line/domain and concurrency",
         [r"write|写|territory|写域|concurren|并发"], r".+"),
        ("return contract/channel", [r"return|回传|返回通道|return channel"], r".+"),
        ("decision block", [r"decision|决策"], r"decision-definitions\.md|决策块|decision block"),
        ("fast-fail clause and four injections",
         [r"fast[- ]fail|快速失败|injection|注入"], r".+"),
        ("workdir harness triple", [r"workdir|harness"], r"subagent-definitions\.md|harness"),
    ]
    for label, must_match_any, pointer_pattern in field_rows:
        found = False
        for _line, cells, raw in rows:
            if len(cells) < 2:
                continue
            if not all(re.search(term, raw, re.IGNORECASE) for term in must_match_any):
                continue
            if not re.search(pointer_pattern, raw, re.IGNORECASE):
                continue
            if not re.search(r"\.md\b|§", raw):
                continue
            found = True
            break
        assert found, (
            f"input payload field row missing or lacks an existing-owner pointer: {label}"
        )
    _require_patterns(text, [
        ("stage three-part skeleton", r"stage-prompts\.md|three-part skeleton|三段骨架"),
        ("command->skill Inputs/Outputs", r"Inputs|Outputs|命令.{0,10}技能|command.{0,20}skill"),
        ("seven downlink fields", r"seven[- ]field|七字段"),
        ("four injections", r"four injections|四注入"),
        ("workdir harness triple", r"workdir harness|三件套"),
        ("decision block", r"decision[- ]definitions\.md|decision block|决策块"),
        ("no second payload schema", r"no second payload schema|second payload|"
                                     r"no new schema|第二套载荷|不得另起"),
    ], "input envelope mapping")
    schema_files = []
    for path in REPO_ROOT.rglob("*skill-delegation*"):
        if ".git" in path.parts or not path.is_file():
            continue
        name = path.name
        if name.endswith((".json", ".schema", ".schema.json", ".schema.yaml")) or ".schema." in name:
            schema_files.append(path.relative_to(REPO_ROOT).as_posix())
    assert not schema_files, f"second payload schema file present: {schema_files}"


def test_return_required_fields_and_incomplete_refusal():
    text = _owner_text()
    norm = _norm(text)
    _require_patterns(text, [
        ("result/deliverable path", r"result|deliverable|交付物|结果"),
        ("evidence pointer", r"evidence|证据"),
        ("explicit anomaly line", r"anomaly|异常"),
        ("no-anomaly literal", r"未发现异常"),
        ("concurrency requested", r"requested"),
        ("concurrency effective", r"effective"),
        ("concurrency effective_reason", r"effective_reason"),
        ("not_evaluated literal", r"not_evaluated"),
        ("returner identity", r"returner|返回者|returning executor|返回.*身份|身份"),
        ("isolated harness receipt", r"harness="),
        ("harness absent literal", r"harness=absent"),
        ("Termination settlement evidence", r"Termination"),
        ("incomplete refusal", r"incomplete|不完整"),
    ], "return contract")
    _require_sentence(
        norm,
        [r"incomplete|不完整", r"must not|cannot|不得|不"],
        "incomplete return refusal",
    )
    _require_sentence(
        norm,
        [r"must not|cannot|不得|不", r"consume|消费"],
        "parent must not consume incomplete return",
    )
    _require_sentence(
        norm,
        [r"must not|cannot|不得|不", r"fill|backfill|补填"],
        "parent must not fill missing fields",
    )
    assert re.search(r"(isolated|隔离)[^\n]{0,400}(harness=|settlement|结算)", text, re.I | re.S)


def test_failure_propagation_and_inline_preservation():
    text = _owner_text()
    norm = _norm(text)
    _require_patterns(text, [
        ("fast-fail owner pointer", r"fast-fail\.md"),
        ("binary triage", r"triage|分诊|修正|决策"),
        ("anomaly line format", r"ANOMALY:"),
        ("confirmation gate pointer", r"confirmation-gates\.md"),
        ("no new confirmation gate", r"(no new|不新增)[^\n]{0,120}(gate|门)"),
        ("termination owner pointer", r"superagent-definitions\.md"),
        ("termination settlement closed set", r"Termination"),
        ("no new settlement value", r"(must not|不得|禁止)[^\n]{0,160}(new|新增)[^\n]{0,80}"
                                    r"(value|取值)"),
        ("verbatim layer propagation", r"verbatim|逐层原样|原样上送|逐层"),
        ("no fake success", r"fake success|伪装成功"),
        ("no silent retry", r"silent retry|静默重试"),
        ("no silent repair", r"silent repair|静默修复"),
        ("report/retry/stop", r"report"),
        ("inline same semantic contract", r"same semantic contract|同一语义合同|"
                                          r"same contract|相同.*合同"),
        ("dispatch-only fields omitted", r"dispatch-only|派发专属|七字段|seven[- ]field"),
        ("STATE-SYNC notice line", r"STATE-SYNC"),
        ("preserve verbatim", r"preserve|原样保留|verbatim"),
        ("fail-closed", r"fail[- ]closed|失败关闭"),
        ("no fabricate dispatch edge/settlement/harness",
         r"(must not|cannot|不得|禁止)[^\n]{0,200}(fabricat|伪造)"),
        ("shared skill unit identity", r"skill:<name>"),
        ("feedback nesting rule pointer", r"feedback-step\.md"),
        ("no new unit type", r"no new unit type|不产生新单元类型|不新增单元类型"),
    ], "failure propagation and inline preservation")
    assert "未发现异常" in text
    _require_sentence(
        norm,
        [r"STATE-SYNC", r"preserve|原样保留|原样|verbatim|不吞掉|不伪造"],
        "inline preserves STATE-SYNC line",
    )
    _require_sentence(
        norm,
        [r"skill:<name>", r"inline|内联|isolated|隔离"],
        "shared unit identity across forms",
    )
    _require_sentence(
        norm,
        [r"ANOMALY:|异常行", r"verbatim|原样|逐层"],
        "anomaly line propagated verbatim",
    )


def test_chain_rules_and_depth_cap():
    text = _owner_text()
    norm = _norm(text)
    _require_patterns(text, [
        ("parent identity", r"parent|父"),
        ("child identity", r"child|子"),
        ("shared run identity", r"run[-_ ]?id|run 身份|共享 run"),
        ("chain root", r"root|链根"),
        ("depth", r"depth|深度"),
        ("feature context", r"feature|特性上下文"),
        ("per-child attribution", r"per[- ]child|逐子项|each child|每个子项|children|子项"),
        ("aggregate keeps child evidence", r"aggregate|聚合"),
        ("delegation-cycle literal", r"delegation-cycle"),
        ("self/ancestor refusal", r"self|自身|ancestor|祖先|active skill|活动技能"),
        ("no second execution", r"no second execution|不产生第二次执行|second execution"),
        ("run-skills self invocation runner recursion",
         r"run-skills"),
        ("delegation-depth-exceeded literal", r"delegation-depth-exceeded"),
        ("depth cap 2 edges", r"(2|two)\s+(delegation\s+)?edges?|两条委派边|2 条委派边|"
                               r"最多\s*2|at most 2"),
        ("cannot raise depth cap", r"(must not|cannot|may not|不得|不可|不能)[^\n]{0,160}"
                                   r"(raise|抬高|increase|提高|放宽)"),
        ("slot/budget fact pointer", r"concurrency-slot-and-reserve\.yaml"),
        ("unit_count_ceiling", r"unit_count_ceiling"),
        ("per-run cap", r"per-run cap|per run cap|per-run"),
        ("not_evaluated literal", r"not_evaluated"),
        ("legal process carriers", r"fork|subprocess"),
        ("inline never concurrency", r"inline|内联"),
        ("write domain/territory", r"write domain|write-domain|写域|territory"),
        ("single-writer", r"single-writer|单写者"),
        ("line registry", r"line[- ]registry"),
        ("worktree-per-write-line", r"worktree-per-write-line"),
        ("ownership mechanism", r"ownership"),
        ("no second lock", r"no second lock|不引入第二把锁|第二把锁"),
    ], "chain and recursion rules")
    _require_sentence(
        norm,
        [r"delegation-cycle", r"no second execution|不产生第二次执行|second execution|不执行"],
        "cycle refusal produces no second execution",
    )
    _require_sentence(
        norm,
        [r"inline|内联", r"never|永不计|not counted|不计"],
        "inline never counts as concurrency",
    )
    _require_sentence(
        norm,
        [r"delegation-depth-exceeded", r"runtime|运行时|static|静态"],
        "depth-exceeded runtime vs static note",
    )
    _require_sentence(
        norm,
        [r"aggregate|聚合", r"evidence|证据"],
        "aggregate keeps child evidence",
    )
    assert re.search(r"static.{0,240}(not|no|不).{0,160}delegation-depth-exceeded"
                     r"|delegation-depth-exceeded.{0,240}static", norm, re.I), (
        "owner page must state the static checker does not emit delegation-depth-exceeded"
    )


def _allowance_sentence(text: str):
    norm = _norm(text)
    parts = re.split(r"(?<=[.!?。！？])\s+", norm)
    hits = []
    for sentence in parts:
        low = sentence.lower()
        if (
            "isolated-subagent" in low
            and ("declar" in low)
            and ("skill.md" in low or "bounded task authority" in low or "bounded leaf" in low)
        ):
            hits.append(sentence.strip())
    return hits


def test_anti_nesting_additive_boundary_and_sync():
    owner = _owner_text()
    assert "driver_loop_targets" in owner, (
        "owner page must point at the single machine-readable driver/loop roster fact"
    )
    assert "shared/declarations/facts/skill-delegation.yaml" in owner, (
        "owner page must point at the skill-delegation declaration fact"
    )
    subagent = _read(SUBAGENT)
    run_agent = _read(RUN_AGENT)
    norm_sub = _norm(subagent)
    norm_run = _norm(run_agent)
    for ban in THREE_BANS:
        assert ban in norm_sub, f"original ban lost from subagent-definitions.md: {ban}"
        assert ban in norm_run, f"original ban lost from run-agent/SKILL.md: {ban}"

    sub_hits = _allowance_sentence(subagent)
    run_hits = _allowance_sentence(run_agent)
    assert len(sub_hits) == 1, (
        f"expected exactly one bounded allowance sentence in subagent-definitions.md, got {len(sub_hits)}"
    )
    assert len(run_hits) == 1, (
        f"expected exactly one bounded allowance sentence in run-agent/SKILL.md, got {len(run_hits)}"
    )
    assert sub_hits[0] == run_hits[0], (
        "the additive allowance sentence must be identical in subagent-definitions.md and run-agent/SKILL.md"
    )
    allowance = sub_hits[0]
    _require_patterns(allowance, [
        ("one declared target", r"exactly one|one declared|单一|恰好一个|一个已声明|"
                                r"one .*declared"),
        ("non-driver/loop target", r"not a driver/loop|non-driver/loop|不是 driver/loop|"
                                   r"not driver/loop|不是 driver|非 driver"),
        ("SKILL.md bounded task authority", r"SKILL\.md"),
        ("bounded leaf authority", r"bounded task authority|bounded leaf|有界任务权威|叶子"),
        ("does not load other skills", r"not load|不加载|not instruct|no search|不搜索"),
        ("no search/menu", r"search|搜索|menu|菜单"),
        ("no dispatch_duty grant", r"dispatch_duty"),
        ("leaf stays leaf", r"leaf|叶子"),
        ("depth/cycle bounds", r"depth|深度|cycle|循环"),
    ], "anti-nesting allowance sentence")

    scan_sets = {
        "MUST NOT reference any driver/loop skill": {
            "shared/definitions/subagent-definitions.md",
            "skills/internal/run-agent/SKILL.md",
        },
        "MUST NOT instruct the subagent to load any skill": {
            "shared/definitions/subagent-definitions.md",
            "skills/internal/run-agent/SKILL.md",
            "skills/external/sdd-loop-driver/references/decomposition-model.md",
        },
        "MUST NOT contain loop logic": {
            "shared/definitions/subagent-definitions.md",
            "shared/definitions/superagent-definitions.md",
            "skills/internal/run-agent/SKILL.md",
        },
    }
    shipped_files = []
    for root_name in ("shared", "skills", "templates", "docs"):
        for path in (REPO_ROOT / root_name).rglob("*"):
            if path.is_file() and path.suffix in {".md", ".yaml", ".yml", ".py", ".sh", ".txt", ".json"}:
                shipped_files.append(path)
    for ban, expected in scan_sets.items():
        found = set()
        for path in shipped_files:
            content = _norm(path.read_text(encoding="utf-8", errors="replace"))
            if ban.lower() in content.lower():
                found.add(path.relative_to(REPO_ROOT).as_posix())
        assert found == expected, (
            f"ban literal {ban!r} must stay exactly in its existing places; got {sorted(found)}"
        )


def _assert_unlanded_carrier_only_negative(text: str, label: str) -> None:
    norm = _norm(text)
    low = norm.lower()
    needle = "delegation-reuse carrier"
    start = 0
    negatives = ("not", "no ", "absent", "unlanded", "未落地", "不依赖", "不得",
                 "禁止", "gap", "缺口", "不存在")
    while True:
        index = low.find(needle, start)
        if index < 0:
            return
        window = norm[max(0, index - 220):index + len(needle) + 220].lower()
        assert any(marker in window for marker in negatives), (
            f"{label} treats the unlanded delegation-reuse carrier as an existing mechanism"
        )
        start = index + len(needle)


def test_nested_sdd_orthogonality_and_untouched_superagent():
    text = _owner_text()
    superagent = REPO_ROOT / SUPERAGENT_REL
    assert superagent.is_file(), f"missing read-only owner: {SUPERAGENT_REL}"
    assert hashlib.sha256(superagent.read_bytes()).hexdigest() == \
        READ_ONLY_OWNER_HASHES[SUPERAGENT_REL], "superagent-definitions.md must remain untouched"
    pre_action = REPO_ROOT / PRE_ACTION_REL
    assert pre_action.is_file(), f"missing read-only owner: {PRE_ACTION_REL}"
    assert hashlib.sha256(pre_action.read_bytes()).hexdigest() == \
        READ_ONLY_OWNER_HASHES[PRE_ACTION_REL], \
        "pre-action-structure-review-definitions.md must remain untouched"
    _require_patterns(text, [
        ("nested-invocation owner pointer", r"nested-invocation\.md"),
        ("nested SDD", r"nested SDD|嵌套\s*SDD|SDD run"),
        ("orthogonality", r"orthogonal|正交"),
        ("must not start/host/replace nested SDD",
         r"(must not|cannot|不得|不可|不能)[^\n]{0,240}(start|host|replace|启动|承载|替代)"),
        ("delegated skill not a driver host", r"driver host|driver 宿主|驱动宿主"),
        ("authorization predicate unchanged", r"authorization|授权|predicate|谓词"),
        ("pre-action record class distinction", r"pre-action-structure-review-definitions\.md"),
        ("no second structure record", r"no second|不写第二份|不同记录类|distinct record|"
                                       r"separate record|分属不同记录类"),
    ], "nested SDD orthogonality")
    _assert_unlanded_carrier_only_negative(text, "owner page")
    checker = REPO_ROOT / "scripts/python/skill-delegation-check.py"
    if checker.is_file():
        _assert_unlanded_carrier_only_negative(
            checker.read_text(encoding="utf-8", errors="replace"), "checker source"
        )
