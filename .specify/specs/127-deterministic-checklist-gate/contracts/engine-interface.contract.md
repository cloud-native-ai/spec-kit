# Contract: 校验器引擎接口与退出契约（engine-interface）

**Feature**: 127-deterministic-checklist-gate → Feature 127 Deterministic Checklist Gate（确定性 checklist 校验门）
**FR 覆盖**: FR-003、FR-004、FR-008、FR-010、FR-014、FR-023
**载体**: `scripts/python/validate-checklist.py`（实现 owner）与 `.specify/scripts/python/validate-checklist.py`（strict 镜像）

本契约规定 [[STR-001]] 的接口面、输入解析、JSON 载荷与退出码语义；检查与 lint 规则正文归
`contracts/check-rules.contract.md` / `contracts/lint-rules.contract.md`，规则叙述 owner 归
`shared/guidelines/checklist-methodology.md`。

## 条款

- **C-01** (single-engine-readonly): 新增一个只读、确定性校验器引擎落在 `scripts/python/validate-checklist.py`（[[STR-001]]），仅用标准库、兼容 `pyproject.toml` 既有 `requires-python = ">=3.8"`、无网络、无第三方依赖、运行零写盘；strict 镜像 `.specify/scripts/python/validate-checklist.py` 由 sync 机制生成并逐字节一致。 (FR-003, FR-023)
- **C-02** (cli-surface): 接口接受必填位置参数 `<checklist.md>` 与可选 `--requirements <path>`、`--repo <root>`、`--json`、`--lint <RULES>`；`-h`/`--help` 与 `--version` 经 `scripts/python/script_interface_cli.py` 契约在任何动作/写盘前回答（帮助含 usage/options/side-effects/exit-codes 四标签；`--version` 输出单行 `<script-name> <framework-version>`，版本运行时读 `pyproject.toml` 不写死字面量）；未声明选项在动作前以退出 2 拒绝。 (FR-004, FR-010)
- **C-03** (requirements-resolution): `--requirements <path>` 显式给出时直接读取；未给出时按 checklist 路径推导——checklist 位于名为 `checklists` 的目录内取其上级目录的 `requirements.md`（checklist 的 `parent.parent / requirements.md`），否则取 checklist 同目录的 `requirements.md`；显式路径缺失/不可读/非 UTF-8/不可解析或推导目标缺失/不可读/不可解析一律退出 2 报输入错误，不得静默判绿。 (FR-004)
- **C-04** (repo-root-resolution): `--repo <root>` 显式给出时必须为存在目录否则退出 2；未给出时从 checklist 路径向上取最近含 `.git`（文件或目录）的祖先为仓库根；仓库根不可解析（非 git 工作树且未给 `--repo`）时 `file-line` 检查判 `degraded` 并报 `label=repo-unresolvable`、`severity=warning` 的 finding，不得静默通过：无 error finding 时总 `status=degraded`（非 `ok`）、退出码仍为 0；存在 error finding 时按 C-06 优先级总 `status=error`、退出码为 1。 (FR-004, FR-008)
- **C-05** (json-schema): `--json` 输出顶层键严格为 `file`（输入路径字符串）、`status`（`ok`/`error`/`degraded`；总 `status` 派生优先级见 C-06）、`checks`（`{label, status, count}` 数组，`status` ∈ `pass`/`fail`/`degraded`）、`errors`（整数，error finding 数）、`warnings`（整数，warning finding 数）、`findings`（`{label, severity, line, message}` 数组，`severity` ∈ `error`/`warning`）、`scanned`（`{lines, items, traceable, traceability_ratio}`）；`checks[]` 每项语义：`count` = 归属该检查的 finding 总数（error + warning；finding label 不要求与 `checks[].label` 同名，如 `file-line` → `repo-unresolvable`、`soft-cap` → `soft-cap-overflow-undeclared`；各 `checks[].count` 之和等于 `errors + warnings`，`errors`/`warnings` 分别为 `findings[]` 中对应 `severity` 的条数），`status` 映射 = 该检查存在 error finding → `fail`；`file-line` 检查在默认仓库根不可解析时 → `degraded`（即使 `count` 仅为 warning）；否则一律 `pass`（含仅产出 warning finding 的检查）；默认结构模式的 `checks[]` 五条固定顺序见 C-07，`soft-cap` 条目定义见 C-14；默认人类可读输出给出逐检查 pass/fail 与计数、总 verdict 及逐条 finding（含行号），与 JSON 同构。 (FR-004, FR-010)
- **C-06** (exit-codes): 退出码语义为 0 = 无 error finding（允许 warning 与 degraded）、1 = 至少一个 error finding、2 = 输入/解析错误（checklist 缺失/不可读/非 UTF-8/0 条 item；requirements 缺失/不可读/不可解析；`--repo` 非存在目录；`--lint` 非法规则名；未知选项）；总 `status` 唯一推导优先级（`error` > `degraded` > `ok`）：存在任何 error finding → `status=error`；否则存在 degraded 检查（`file-line` 因仓库根不可解析）→ `status=degraded`；否则 `status=ok`；`status=error` 与退出码 1 对齐、输入错误不得产出假绿报告。 (FR-004, FR-010)
- **C-07** (lint-mode-selection): `--lint <RULES>` 接受封闭规则名 `scope-predicate-drift`、`modal-verb-consistency`、`credential-channel-cross-reference` 与聚合值 `all`（可重复或逗号枚举，去重保序）；不带 `--lint` 时运行默认结构模式的五项检查——四项结构检查（C-08…C-12：`chk-contiguous`、`traceability`、`forbidden-leading`、`file-line`）加 soft-cap 检查（C-14：`checks[].label` 逐字 `soft-cap`，finding label 为 `soft-cap-overflow-undeclared`），`checks[]` 按该固定顺序恒含这五条；带 `--lint` 时仅运行所选 lint 规则（不运行四项结构检查与 soft-cap 检查），其规则名作为 `checks[].label` 与 `findings[].label`；封闭集之外的规则名按输入错误退出 2。 (FR-010, FR-014)
