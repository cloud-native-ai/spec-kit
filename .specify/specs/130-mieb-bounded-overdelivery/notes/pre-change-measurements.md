# Pre-change measurements — 130-mieb-bounded-overdelivery (implement entry, T001)

- Date (UTC): 2026-12-18T04:23:07Z

- Worktree / repo root: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/130-mieb-bounded-overdelivery`

- HEAD at implement entry (`git rev-parse HEAD`): `3561d13403b9c05e2a1b9930340d975753261b4c`

- All commands run from the worktree repository root; raw outputs below are verbatim.

## 1. Five integration owners and two read-only engines — line counts

$ wc -l shared/definitions/decision-definitions.md shared/guidelines/confirmation-gates.md shared/guidelines/fast-fail.md shared/definitions/context-management-definitions.md shared/definitions/prompt-adherence-definitions.md scripts/python/context-audit.py scripts/python/prompt-adherence.py

   669 shared/definitions/decision-definitions.md
   149 shared/guidelines/confirmation-gates.md
   310 shared/guidelines/fast-fail.md
   212 shared/definitions/context-management-definitions.md
   187 shared/definitions/prompt-adherence-definitions.md
   724 scripts/python/context-audit.py
  1586 scripts/python/prompt-adherence.py
  3837 total

rc=0

## 1b. Five integration owners and two read-only engines — SHA-256 baseline

$ sha256sum shared/definitions/decision-definitions.md shared/guidelines/confirmation-gates.md shared/guidelines/fast-fail.md shared/definitions/context-management-definitions.md shared/definitions/prompt-adherence-definitions.md scripts/python/context-audit.py scripts/python/prompt-adherence.py

977db095022af862ad41bcc9067df608577b88e8ebe08e71b8e11d033f09dbb7  shared/definitions/decision-definitions.md
edf7ad9984baabc6ef1dd45379b9bcc066845820d97eaa941851e8151340ee5e  shared/guidelines/confirmation-gates.md
fabf6e87c9af32241ad116089b81ec00e7ae56b068eae1a7bf1ba89cab75dba8  shared/guidelines/fast-fail.md
473f5074d4f3c44e364d7176cb5e9049d63ea0ea1898a9a6b5ff17c80574768b  shared/definitions/context-management-definitions.md
7709fc65db2d5840cd1af22c58ddb9b7632ad4d0f4e76785dcca36d763abe6b5  shared/definitions/prompt-adherence-definitions.md
ac5df853d34cf27cf86aff3d43a2757a34f883cb70938154f856d31e2807192e  scripts/python/context-audit.py
ce0921538fdc0f797e8972e39004c356eaf35ed421555f24291ad2734039623e  scripts/python/prompt-adherence.py

rc=0

## 2. Instruction template/live byte sizes

$ wc -c templates/instructions-template.md .specify/instructions.md

39104 templates/instructions-template.md
42942 .specify/instructions.md
82046 total

rc=0

## 2b. Instruction template/live top-level section counts

$ grep -c '^## ' templates/instructions-template.md .specify/instructions.md

templates/instructions-template.md:43
.specify/instructions.md:44

rc=0

## 2c. Generator budget constant

$ grep -n '^INSTRUCTIONS_BUDGET_BYTES=' scripts/bash/generate-instructions.sh

131:INSTRUCTIONS_BUDGET_BYTES=43008

rc=0

## 3. Affected pinned-test line readings — F-5 (TOTAL_CAP_BYTES)

$ grep -n 'TOTAL_CAP_BYTES = 43008' tests/contract/test_decision_governance_contracts.py

634:TOTAL_CAP_BYTES = 43008  # raised 40960 -> 43008 (2026-11-28, Feature 113 ambient section)

rc=0

## 3b. Affected pinned-test line readings — F-6 (TPL_EXPECTED / LIVE_EXPECTED)

$ grep -n -E 'TPL_EXPECTED = 43|LIVE_EXPECTED = 44' tests/contract/test_fast_fail_discipline.py

785:    TPL_EXPECTED = 43  # 2026-12-14 Feature 125 Gitignore Discipline: +1 ambient section
786:    LIVE_EXPECTED = 44  # the reconcile carries that same section into the live file

rc=0

## 3c. Affected pinned-test line readings — F-7 (pinning-distribution literals and mutation leg)

$ grep -n -E 'expected 43|expected 44|"TPL_EXPECTED = 43"|"LIVE_EXPECTED = 44"' tests/contract/test_pinning_distribution.py

194:    assert tpl.group(1) == "43", f"TPL_EXPECTED is {tpl.group(1)}, expected 43"
195:    assert live.group(1) == "44", f"LIVE_EXPECTED is {live.group(1)}, expected 44"
534:    reverted = source.replace("TPL_EXPECTED = 43", "TPL_EXPECTED = 42").replace(
535:        "LIVE_EXPECTED = 44", "LIVE_EXPECTED = 43")

rc=0

## 4. scan-confirmation-gates.py --json baseline (full output)

$ python3 scripts/python/scan-confirmation-gates.py --json

{
  "total": 30,
  "gates": [
    {
      "id": "gate-001",
      "file": "templates/commands/session.md",
      "line": 58,
      "trigger": "Same-name conflict: if `.session-export/<name>/` already exists, refuse by default. Override (覆盖) only through an **inte",
      "action_class": "governance_kept",
      "verdict": "keep_gate",
      "evidence": "治理保留清单(路径命中)"
    },
    {
      "id": "gate-002",
      "file": "templates/commands/tools.md",
      "line": 51,
      "trigger": "6. **invoke** → follow the **preview → confirm → execute** gate below.",
      "action_class": "governance_kept",
      "verdict": "keep_gate",
      "evidence": "治理保留清单(路径命中)"
    },
    {
      "id": "gate-003",
      "file": "templates/commands/tools.md",
      "line": 85,
      "trigger": "### Invoke Mode (preview → confirm → execute)",
      "action_class": "governance_kept",
      "verdict": "keep_gate",
      "evidence": "治理保留清单(路径命中)"
    },
    {
      "id": "gate-004",
      "file": "templates/commands/tools.md",
      "line": 88,
      "trigger": "Invocation is gated. The command MUST NOT execute a tool before explicit user confirmation:",
      "action_class": "governance_kept",
      "verdict": "keep_gate",
      "evidence": "治理保留清单(路径命中)"
    },
    {
      "id": "gate-005",
      "file": "templates/commands/tools.md",
      "line": 93,
      "trigger": "3. **Confirmation gate** — prompt `Proceed with execution? (yes/no)` and execute **only** on an explicit `yes`. On anyth",
      "action_class": "governance_kept",
      "verdict": "keep_gate",
      "evidence": "治理保留清单(路径命中)"
    },
    {
      "id": "gate-006",
      "file": "skills/external/create-docs/SKILL.md",
      "line": 100,
      "trigger": "### Tiered Confirmation（分级确认门禁）",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-007",
      "file": "skills/external/create-docs/SKILL.md",
      "line": 118,
      "trigger": "- **R4 写作计划 (inline)**: per document — target path, doc type, title, outline, and the diagram its plan names (R2). Pure-",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-008",
      "file": "skills/external/git-utils/SKILL.md",
      "line": 40,
      "trigger": "**分级确认门禁**：",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-009",
      "file": "skills/external/git-utils/SKILL.md",
      "line": 74,
      "trigger": "当托管块已填写且有操作参数时进入：用户指令并入期望态，按下列操作收敛；写远端/直接合入遵循 Overview 的分级确认门禁。命令见 [execute-commands.md](./references/execute-commands.m",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-010",
      "file": "skills/external/sdd-loop-driver/SKILL.md",
      "line": 187,
      "trigger": "- 合并/push 维持确认门控破坏性分类：缺省本地合并；push 须经入口显式授权。",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "破坏性清单关键词:push"
    },
    {
      "id": "gate-011",
      "file": "skills/external/sdd-loop-driver/references/cli/index.md",
      "line": 77,
      "trigger": "- A profile update MUST NOT change sentinel semantics, the watcher 判定 state machine or 退出码 (exit codes), 确认门 (confirmati",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-012",
      "file": "skills/external/sdd-loop-driver/references/dispatch-recipes.md",
      "line": 200,
      "trigger": "- **回环规则（两门同构，一轮有界）**：门发现的问题回上游阶段修复（checklist 项失败 → 重派 plan 或 tasks；analyze CRITICAL/HIGH → 重派 requirements/plan/tasks 对",
      "action_class": "reversible",
      "verdict": "auto_execute",
      "evidence": "两级判据:可逆动作自动执行"
    },
    {
      "id": "gate-013",
      "file": "skills/external/sdd-loop-driver/references/dispatch-recipes.md",
      "line": 201,
      "trigger": "- **合并收尾（git 状态判定，不设哨兵）**：本步即收口的执行侧——提交 / 合并 / 推送的**步骤与报告字段**由 `.specify/shared/workflow/artifact-commit-step.md` § Clos",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "破坏性清单关键词:推送"
    },
    {
      "id": "gate-014",
      "file": "skills/internal/create-team/references/operating-loops.md",
      "line": 40,
      "trigger": "- 「分级确认门禁」（人在场）≠「成熟度 + kill-switch」（可无人值守）",
      "action_class": "governance_kept",
      "verdict": "keep_gate",
      "evidence": "治理保留清单(路径命中)"
    },
    {
      "id": "gate-015",
      "file": "skills/internal/create-team/references/summary-mapping.md",
      "line": 216,
      "trigger": "被调技能默认有四道逐层交互确认门禁;团队触发是自动流程,故 MUST 以**非交互模式**调用,并在报告 `## 元信息` 标注该事实。装载用 `--load`(每次从台账重建)而非 `--update`:累积状态的权威在团队台账,不在派生",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "破坏性清单关键词:删除"
    },
    {
      "id": "gate-016",
      "file": "skills/internal/create-tools/SKILL.md",
      "line": 67,
      "trigger": "- **Never execute the tool while defining it.** Authoring is a write-a-record operation. Invocation is a separate mode b",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-017",
      "file": "skills/internal/debt-audit/SKILL.md",
      "line": 57,
      "trigger": "On user authorization: data reclamation goes to `/speckit.sanitize` (its lanes and confirmation gates own the execution)",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-018",
      "file": "skills/internal/implement-feature/SKILL.md",
      "line": 84,
      "trigger": "- If genuinely unresolved items remain: STOP, show table, ask **\"Proceed anyway? (yes/no)\"**.",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-019",
      "file": "skills/internal/improve-tools/SKILL.md",
      "line": 53,
      "trigger": "- **Never invoke the tool to \"test\" an improvement.** Verification is limited to checking that the source resolves. Actu",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-020",
      "file": "skills/internal/manage-features/SKILL.md",
      "line": 69,
      "trigger": "backward (e.g. Implemented → Draft) without explicit user confirmation. Narrow",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-021",
      "file": "skills/internal/manage-history/SKILL.md",
      "line": 230,
      "trigger": "5. **The seam writes only after confirmation**: Steps 0 and A leave the working tree byte-identical, the execute segment",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "破坏性清单关键词:delete"
    },
    {
      "id": "gate-022",
      "file": "skills/internal/run-interview/SKILL.md",
      "line": 115,
      "trigger": "| **Exit gate** | Per-mode convergence criterion above → present the consolidated understanding → **explicit user confir",
      "action_class": "governance_kept",
      "verdict": "keep_gate",
      "evidence": "治理保留清单(路径命中)"
    },
    {
      "id": "gate-023",
      "file": "skills/internal/sanitize-materials/SKILL.md",
      "line": 3,
      "trigger": "description: Framework material hygiene governance for the Spec Kit workspace — scan framework-owned materials (parked i",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "破坏性清单关键词:delete"
    },
    {
      "id": "gate-024",
      "file": "skills/internal/summarize-project/SKILL.md",
      "line": 82,
      "trigger": "四项核心内容各设门禁，按序逐层确认：起草 → 呈现 → 等待确认（通过/修改/跳过）。门禁 1 项目概览（含 `### 整体进度摘要`）；门禁 2 项目里程碑（跟踪表格 + 条件出图的里程碑视图 `happens` 条目 + 锚定 + 进度",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-025",
      "file": "skills/internal/summarize-project/references/data-model.md",
      "line": 28,
      "trigger": "- 结构在上下文中定稿后进入确认门禁；门禁通过即冻结，所有派生物（图表、叙述）必须与冻结的结构逐字一致。",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-026",
      "file": "skills/internal/summarize-project/references/degradation.md",
      "line": 196,
      "trigger": "**门禁仍走**：概览/里程碑/WBS/甘特四道确认门禁不跳过；但退化章节向用户呈现的是\"降级形态 + 材料声明\"，用户确认的是\"这些内容确实无材料、如实声明\"，而非确认一份编造内容。里程碑/甘特门禁在完全缺失时呈现的即\"本节不出图 + 声",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-027",
      "file": "shared/definitions/tool-definitions.md",
      "line": 123,
      "trigger": "Prompt: `Proceed with execution? (yes/no)`",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-028",
      "file": "shared/guidelines/task-complexity-rubric.md",
      "line": 14,
      "trigger": "| **High-stakes / Ambiguous** | High blast radius (shared infra, data migration, security, public API); hard or irrevers",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    },
    {
      "id": "gate-029",
      "file": "shared/patterns/unattended-loop-pattern.md",
      "line": 61,
      "trigger": "The stage prompt skeleton carries the unattended-safe defaults, each owned by an existing discipline (referenced, not re",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "破坏性清单关键词:push"
    },
    {
      "id": "gate-030",
      "file": "shared/workflow/glossary.md",
      "line": 82,
      "trigger": "without explicit user confirmation. The engine refuses an `auto` write over a `user` entry",
      "action_class": "destructive",
      "verdict": "keep_gate",
      "evidence": "存疑从严(无可逆动作上下文)"
    }
  ],
  "by_class": {
    "governance_kept": 7,
    "destructive": 22,
    "reversible": 1
  },
  "by_verdict": {
    "keep_gate": 29,
    "auto_execute": 1
  },
  "baseline_delta": null,
  "violations": []
}

rc=0

## 5. Features registry reading

$ grep -n '^\*\*Total Features\*\*' .specify/features.md

7:**Total Features**: 124

rc=0

## 5b. Features registry data-row count

$ grep -cE '^\| [0-9]{3} ' .specify/features.md

124

rc=0

## 5c. Features registry 130 row

$ grep -n '^| 130 ' .specify/features.md

140:| 130 | MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好） | 从 ai-harness 移植 MIEB 有界超量交付：单一含义 owner（概念、封闭五成员增量集、原子小步界与 per-run 上限、correction-only 裁定天花板、非目标、证据门与逐字回退、两投影、读数 schema、三判决、降级状态、五边界）+ 单一声明事实条目（判决/状态/类别允许量/度量与阈值/上限/投影字段/类与 disposition 域/三组理由集）+ 确定性只读 context-assessment 引擎（CLI 契约、封闭报告面、--help/--version、0/2 退出码、零写入、无网络）+ 五既有 owner 指针集成（decision-definitions / confirmation-gates / fast-fail / context-management / prompt-adherence）+ instructions 常驻节（预算钉值）+ 五种子场景与守卫；不新增存储/决策类/确认门/上下文层/遵从度信号。 | Planned | .specify/features/130-mieb-bounded-overdelivery.md | .specify/specs/130-mieb-bounded-overdelivery/requirements.md | 2026-12-18 (requirements: 新建 Feature 130（固定身份：ID 130 / slug mieb-bounded-overdelivery / branch 130-mieb-bounded-overdelivery）；29 FR / 11 SC / 16 assumptions / 12 RS / 10 EP / 7 STR；validator ok 0 error / 0 warning（448 行 / 40 definition rows / 7 shared strings）；flow-class lookup execution / - / source=declaration；pre-analyze --stage requirements decision=pass（0 error / 29 预期 missing-path advisory）；E3 not-run-docs-only；绑定待 clarify 复扫（A-09）); 2026-12-18 (clarify: Mode A 无人值守自裁 8 条 Clarifications 行（Q 9 → 17，append-only）；回写 FR-008/011/016/017/018/019/025、SC-010、A-05/A-09/A-12/A-15、Q-01 closed、Related Feature；Feature 绑定复扫**保留绑定 130、不改绑**；引擎固定 `scripts/python/mieb-assessment.py`（+镜像）；夹具 `tests/fixtures/mieb/` 五场景 id（typo/omitted-flag/semantic-error/no-evidence/over-reach）；拒绝理由集封闭恰八类；instructions 预算按 Feature 113 smallest-N*1024 rule；数值标定归单一 facts 条目（Q-01 closed）；validator ok 0/0（461 行 / 40 definition rows / 7 shared strings）；pre-analyze pass（0 error / 37 预期 missing-path advisory）；overlap clear；E3 not-run-docs-only（stage_base=4b06ba233，test-evidence/clarify.jsonl）); 2026-12-18 (plan: plan.md / research.md / data-model.md（12 E + 12 I）/ 4 契约 35 条款（C-01…C-08、C-10…C-17、C-20…C-29、C-40…C-48）/ quickstart.md（S-1…S-6）/ feature-ref.md（29 FR / 11 SC 行、5 声明交付根、overlap 44 关系已裁定）；标定 `bounded_max_at: 3` / `per_run_cap: 3`；Expected Artifact Set 122 成员（含 90 夹具、3 pinned-test）；Fact Impact Sweep affected 3 个既有测试文件；pre-analyze --stage plan decision=pass（0 error，仅预期 missing-path advisory）；validate-decision-tensions ok（3 记录）；decomposition proceed（29 FR / 120 上限）；同作者审计 A/B 执行并回写（test-evidence/plan-audit.md、plan-gates.txt）；状态 Draft → Planned；E3 not-run-docs-only，stage_base=b4cdca54b); 2026-12-18 (tasks: tasks.md 落盘（51 任务行 / 11 相位；Tests Mode ON（宪法 IV）；35 条款各恰认领一次（35/35）；FR 29/29；Plan-Derived Coverage 125 行（122 Expected Artifact Set 成员 + 3 affected pinned-test）；validate-tasks PASS 0/0；decomposition-check --mode tasks proceed（fr=29 / task=51）；pre-analyze-check --stage tasks decision=pass（0 error / 422 预期 missing-path advisory）；account-clause-coverage status ok（claimed 35、FR 29/29、uncovered beyond baseline 0）；coverage-baseline.txt 冻结 787 行（base-sha 3b5c89d9f）；FR-002 citation 修复至 C-46（contracts/scenarios-and-guards.contract.md + feature-ref.md，minor）；E3 not-run-docs-only（stage_base=3b5c89d9f）；状态保持 Planned) |

rc=0

## 5d. Feature 130 detail status

$ grep -n '^\*\*Status\*\*' .specify/features/130-mieb-bounded-overdelivery.md

6:**Status**: Planned

rc=0

## 6. Design inputs read-only verification — line counts

$ wc -l .specify/specs/130-mieb-bounded-overdelivery/plan.md .specify/specs/130-mieb-bounded-overdelivery/research.md .specify/specs/130-mieb-bounded-overdelivery/data-model.md .specify/specs/130-mieb-bounded-overdelivery/feature-ref.md

   507 .specify/specs/130-mieb-bounded-overdelivery/plan.md
   221 .specify/specs/130-mieb-bounded-overdelivery/research.md
   145 .specify/specs/130-mieb-bounded-overdelivery/data-model.md
   104 .specify/specs/130-mieb-bounded-overdelivery/feature-ref.md
   977 total

rc=0

## 6b. Design inputs read-only verification — SHA-256

$ sha256sum .specify/specs/130-mieb-bounded-overdelivery/plan.md .specify/specs/130-mieb-bounded-overdelivery/research.md .specify/specs/130-mieb-bounded-overdelivery/data-model.md .specify/specs/130-mieb-bounded-overdelivery/feature-ref.md

6813a6f6bb79b60582a0aa7dce91561c521abc1946207c930c4e9b051beac5f2  .specify/specs/130-mieb-bounded-overdelivery/plan.md
1324fc3de327e73e203841f64c8ca8f2a7058b257450585537f281ca52af38d1  .specify/specs/130-mieb-bounded-overdelivery/research.md
06ea3b322cb3a99b3228fb0d0591acdbaf584ed4ea676b8e6f1f25f025c2a83d  .specify/specs/130-mieb-bounded-overdelivery/data-model.md
88f11d7583f0207087f373c46d64d48ada789ad24b027cf111efe6ecb2414f96  .specify/specs/130-mieb-bounded-overdelivery/feature-ref.md

rc=0

## 6c. Design inputs read-only verification — working-tree status (empty = untouched)

$ git status --porcelain -- .specify/specs/130-mieb-bounded-overdelivery/plan.md .specify/specs/130-mieb-bounded-overdelivery/research.md .specify/specs/130-mieb-bounded-overdelivery/data-model.md .specify/specs/130-mieb-bounded-overdelivery/feature-ref.md shared/definitions/decision-definitions.md shared/guidelines/confirmation-gates.md shared/guidelines/fast-fail.md shared/definitions/context-management-definitions.md shared/definitions/prompt-adherence-definitions.md scripts/python/context-audit.py scripts/python/prompt-adherence.py



rc=0

## 7. Failure-name baseline pointer

Failure-name baseline path / capture flag / comparison form: see `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated).

The implement-entry full-suite baseline captured before T001 is recorded in the E2 baseline row of the line state spine; its evidence output is `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/implement-e2-baseline.txt` and its failure-name list is `.specify/specs/130-mieb-bounded-overdelivery/baseline-failed.txt`.
