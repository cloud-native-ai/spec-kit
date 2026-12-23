# repair-r1 — analyze 门回环修复 — 131-pre-action-structure-review

- Line: `131-pre-action-structure-review` / run `r20261218T024027Z-131a` / stage `repair-r1`（analyze 第 1 轮经确认 HIGH，共 1 条）
- Date: 2026-12-18 · base: `1ff1964cb`（checkpoint 05）
- Trigger input: `test-evidence/analyze/a1-findings.md` `a1-F002`；verifier verdict `confirm` / `severity_after=HIGH`（`131-pre-action-structure-review-analyze-a1-a1-f002.verdict.json`）

## Findings closed 1/1

### a1-F002 — HIGH — 欠指定（closed）

- **缺口**：SC-010 的遏制性断言 “zero new failed test names against the baseline” 缺基线参照物与采集/冻结定义——requirements 未定义失败名基线指向哪个提交/文件/命令；EP-005 仍 `unverified` 且只写“冻结名字级基线”；SC-010 Source 也只说 compared against the baseline failure names。
- **修复**：以既有 owner 为唯一真源（pointer-not-copy），把 SC-010 的失败名基线绑定为：
  - **基线参照物 / 冻结方式**：implement 起点（首个任务前）未编辑树上的 `baseline` 槽位全量套件捕获，经 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt` 落盘并冻结为 `<spec-dir>/baseline-failed.txt`（sorted failed-test-id name list）；
  - **比较单元与允许差异**：比较单元 = 失败测试名集合（名称级，非计数）；允许差异集 = 空；判据 = closure 槽位 `--names-out` 捕获相对冻结基线的名称级 `comm -13 <spec-dir>/baseline-failed.txt <closure-slot --names-out capture>` 差集为空；
  - **owner 指针（不复述他 owner 规则）**：槽位时点/顺序、全量口径、路径拼写与比较形态 owner = `skills/external/sdd-loop-driver/references/efficiency-model.md` §2（两槽位测试预算）；`--names-out` 捕获运行形态 owner = `.specify/skills/internal/implement-feature/SKILL.md` § Test runs；四锚点与「基线取得后 MUST NOT 重取」owner = `.specify/shared/guidelines/test-execution-efficiency.md` § 测量的四个锚点 / § 测量的取舍：一次执行，一份证据。
- **修改位置（`requirements.md`，4 行）**：
  - L317（RS-010 联合验收）：`全量套件相对基线零新增失败名` → `全量套件相对冻结失败名基线（<spec-dir>/baseline-failed.txt，定义见 SC-010）零新增失败名`；
  - L331（EP-005）：Premise/Evidence 对齐 SC-010 绑定与 owner 指针，Status 维持 `unverified`（待 implement 起点按绑定参照物实测收集与基线冻结）；
  - L351（SC-010）：追加冻结失败名基线的参照物、采集命令、比较单元、空允许差异集与 owner 指针；
  - L364（SC-010 Source）：改为 closure 槽位捕获完整输出与 `--names-out` 失败名单相对 `<spec-dir>/baseline-failed.txt` 的名称级 `comm -13` 差集（空）。
- **未变不变量**：`**Input**` 未触碰；25 FR / 10 SC 计数与编号不变；未触碰任何 plan-owned 制品（`PLAN-EDIT:` 声明：无）；dated checklist `checklists/requirements-quality-2026-12-18.md` 未改动；未写 journal.md / 状态脊 / 他线文件。

## Gate readings（真实输出见 `test-evidence/repair-r1-gates.txt`）

- `validate-requirements.py`：0 error / 0 warning（rc 0）
- `pre-analyze-check.py --stage requirements`：decision=pass errors=0（rc 0；edited-line findings 为空）
- `pre-analyze-check.py --stage plan`：decision=pass errors=0（rc 0）
- `pre-analyze-check.py --stage tasks`：decision=pass errors=0（rc 0）
- `audit-plan-changes.py --base 1ff1964cb --head HEAD`（声明文件空）：touched_paths=[]，undeclared=false，classification=none（rc 0）
- `validate-tasks.py`：PASS，0 error / 0 warning（rc 0）

## Anomalies

未发现异常
