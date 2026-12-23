# Feature Detail: File Space-Time Coordinate（文件时空坐标）

**Feature ID**: 137
**Name**: File Space-Time Coordinate（文件时空坐标）
**Description**: 将既有 Feature 135 的时空定位能力原地演进为「文件时空坐标（File Space-Time Coordinate）」：以简单明了的中英文双语术语定义，协议前缀固定 `file://`，规范形态 `file://<filepath>@<hash>`（`<filepath>` 为仓库根相对 POSIX 路径，`<hash>` 为 Git 版本标识，按最后一个 `@` 切分）；只定位 Git 提交树中的文件条目而非文件内容，彻底移除 `[#<selector>]` / `line`/`heading`/`symbol` 锚点与 `content_identity` 维度，任何含 `#` 的输入与旧格式 `<40bit>:<path>` 一律 `invalid-locator`（exit 1）拒绝且不静默兼容；原地更新唯一 owner（`shared/definitions/path-time-positioning-definitions.md`）、唯一声明事实（`shared/declarations/facts/path-time-positioning.yaml`，键保持 `path-time-positioning`、`contract.yaml` 保持 122 行）、唯一只读确定性引擎（`scripts/python/path-time-positioning.py`）、6 个守卫、glossary 词条、framework-map 三行与含旧字面量的接线指针；不新增第二套协议/owner/fact/引擎/存储/命令/技能/依赖，不回溯改写 135/136 历史档案与状态。
**Status**: Draft
**Created**: 2026-12-23
**Last Updated**: 2026-12-23（requirements 落盘：FR-001…FR-022 / SC-001…SC-010 / Shared Strings 10 / A-01…A-18 / RS-001…RS-007 / EP-001…EP-007；validator status ok 0 error / 0 warning（401 行 / 32 definition rows / 10 shared strings）；flow-class lookup execution / - / source=declaration；pre-analyze --stage requirements decision=pass（0 error / 0 advisory；fr=22 sc=10）；decomposition --mode plan decision=proceed（fr=22）；overlap decision=clear（current_paths=0；135/136 重叠归属交 plan Fact Impact Sweep 裁决记录于 test-evidence/overlap.txt）；E3 not-run-docs-only stage_base=`2e4bfa60a04c8c64d2bbb38207c09878f55535fb`；`**Input**` 195 chars / 423 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`；Total Features base 129 → 130（校正 brief 陈旧 128→129，A-18）；135/136 状态保持 Ready for Review 未动；`PLAN-EDIT: none`）

**Readers**: spec-kit 维护者、框架代理与贡献者、以及需要核对 Feature 137（File Space-Time Coordinate（文件时空坐标））的问题范围、需求契约、当前状态与交付面的下游项目读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定。
**Reading scenario**: 当需要核对 Feature 137 的术语、`file://<filepath>@<hash>` 规范形态、selector/anchor 移除与旧格式拒绝、137 对 135 的取代关系、阶段状态或 requirements 阶段证据时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `137-file-spacetime-coordinate` (2026-12-23, fixed identity 137 / slug `file-spacetime-coordinate`, base `2e4bfa60a04c8c64d2bbb38207c09878f55535fb`).

Motivation: Feature 135 (`Path-Time Positioning（文件路径的时空定位）`) shipped 2026-12-22 with a compound term, a `<commit>:<path>[#<anchor>]` grammar carrying content anchors (`line`/`heading`/`symbol`) and optional `content_identity`. The user's 2026-12-23 commission asks for three usability changes: bilingual simple-word definition of "文件的时空坐标" with a `file://` protocol prefix; positioning a **file** rather than file contents, so `[#<selector>]` must not exist; and a more general `<filepath>@<hash>` format (Go-module style). Feature 137 evolves 135's unique delivery surfaces in place — owner doc, declaration fact (same fact key / same 122-line contract registration), read-only deterministic engine, six guards, glossary entry, framework-map rows and wiring pointers — and adds no second protocol, owner, fact, engine, store, command or skill. 137 supersedes 135's coordinate protocol definition while 135's dated artifacts and `Ready for Review` status stay untouched.

## Latest Review

Requirements 阶段（2026-12-23，无人值守自裁决）：

- **委托逐字承载**：`**Input**` 精确承载 brief §1 的用户原文（195 字符 / UTF-8 423 字节 / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`，含 13 连续空格、换行与 3 前导空格），复算见 `test-evidence/verbatim-check.txt`（FR-001、SC-009）。
- **双语简明术语与 `file://` 前缀（US1）**：首选术语 `文件时空坐标（File Space-Time Coordinate）`（STR-007），登记可检索别名（用户原话「文件的时空坐标」、「时空坐标」、「coordinate」）与旧名历史来源；owner 声明/定义章与 glossary 词条双语绑定；协议前缘固定字面 `file://`（STR-004）；规范形态 `file://<filepath>@<hash>`（FR-002…FR-004、SC-001）。
- **只定位文件、移除 anchor/selector（US2）**：定位对象严格为提交树常规文件 blob（tree/symlink/gitlink 判 `not-a-file`）；`anchor`/`selector`/`content_identity` 从语法/模型/action 参数/错误分支移除；`anchor_kinds` 从事实移除；`anchor-unresolvable` 与 `content-mismatch` 从结果类别移除；任何未转义 `#`（含 `#line=3`/`#heading=`/`#symbol=`/`[#<selector>]`）一律 `invalid-locator`（STR-006，exit 1）；文件内部行/标题定位仍归既有 `path:line`/`path#Heading`（FR-005、FR-007、FR-016、SC-002）。
- **通用格式与旧格式拒绝（US3）**：`file://<filepath>@<hash>`；按最后 `@` 切分（路径可含 `@`，如 `user@host/file.py`）；`%`/`#` 仅以 `%25`/`%23`（STR-009/STR-010）大写编码、单次解码；路径安全保留；`format` 只接受完整小写 40/64 位 commit hash + 合法 filepath；`parse(format(x)) == x`；`resolve`/`check` 归一化 `@HEAD`/branch/tag/缩写为完整 hash、返回 `blob` 对象 ID 与工作区观察四值；旧 `<40hex>:src/app.py` 与 selector 输入一律 `invalid-locator`（exit 1）不静默兼容（FR-006…FR-008、FR-009、FR-011、SC-003、SC-005）。
- **引擎、封闭集与事实演进（US4）**：四动作 `parse`/`format`/`resolve`/`check`；结果类别精简为 9 值闭集；退出码 0/1/2 且 `2>1>0`；只读确定性、零写盘/零网络/不 fetch/不改 Git 状态、双跑逐字节一致；事实键保持 `path-time-positioning`（STR-008）、`contract.yaml` 保持 122 行、`canonical_form_tokens` 更新为 `file://` + `@`、结果类别精简、启动断言失配 exit 2（FR-009…FR-013、SC-004）。
- **原地复用演进（US5）**：唯一 owner/fact/engine 同路径更新；6 守卫、glossary、framework-map 与含旧字面量接线同步；不并置第二套；既有 owner 语义不变；135/136 档案与状态保持（FR-014…FR-018、SC-005、SC-007、SC-008）。
- **保真、载体与闭合（US6）**：`features.md` 137 行与详情 `Draft`、`Total Features` 129→130（校正 brief 陈旧 128→129，A-18）；范围闭合按五要件包含式声明（SC-009）；docs/镜像/client-neutral 纪律（FR-019…FR-021、SC-008…SC-010）。
- **门读数**：`validate-requirements.py` status ok（0 error / 0 warning；401 行 / 32 definition rows / 10 shared strings）；`flow-class-check.py --action lookup` → `flow_class=execution`、`flow_type=-`、`source=declaration`（rc 0）；`pre-analyze-check.py --stage requirements` decision=pass（0 error / 0 advisory；fr=22 sc=10）；`decomposition-check.py --mode plan` decision=proceed（fr_count=22）；`overlap-check.py` decision=clear（无 delivery 声明；135/136 重叠归属裁决交 plan Fact Impact Sweep，记录于 `test-evidence/overlap.txt`）；E3 `not-run-docs-only`（`test-evidence/requirements.jsonl`，stage_base=`2e4bfa60a04c8c64d2bbb38207c09878f55535fb`）。

## Key Changes

1. Requirements artifact landed: `.specify/specs/137-file-spacetime-coordinate/requirements.md` — FR-001…FR-022 / SC-001…SC-010 / 10 Shared Strings / A-01…A-18 / RS-001…RS-007 / EP-001…EP-007; Flow Class `execution`; commission original preserved verbatim in `**Input**`.
2. Bilingual simple term + `file://` prefix: preferred term `文件时空坐标（File Space-Time Coordinate）`, aliases including user phrase, legacy `Path-Time Positioning` retained only as history; owner and glossary updated in place (FR-002…FR-004).
3. File-only positioning: remove `anchor`/`selector`/`content_identity` from syntax/model/fact/engine; any raw `#` (including `[#<selector>]`) rejected `invalid-locator` exit 1; file-internal positioning remains with existing `path:line`/`path#Heading` (FR-005, FR-016).
4. Generalized `file://<filepath>@<hash>`: last-`@` split, path safety retained, closed `%25`/`%23` escaping with single decode, `parse(format(x)) == x`, `format` only accepts full lowercase commit hash + valid filepath; `resolve`/`check` normalize refs/abbreviations to full commit hashes against the commit tree blob and keep `blob` ID + four-value workspace observation (FR-006, FR-007, FR-009, FR-011, FR-012).
5. Explicit old-format rejection: `<40hex>:src/app.py` and selector-bearing inputs are rejected `invalid-locator` (exit 1), never silently accepted; rationale recorded (capability just merged, no persisted coordinates needing compatibility; avoids dual-format confusion) (FR-008).
6. Engine and declaration fact evolution in place: four actions, 9-value result closed set (removing `anchor-unresolvable`/`content-mismatch`), exit codes 0/1/2 with `2>1>0`, read-only determinism preserved; fact key `path-time-positioning` kept, `contract.yaml` stays 122 lines, `statement` updated minimally and startup equality asserted (FR-009…FR-013).
7. Reuse-first evolution without a second stack: update existing owner/fact/engine, six guard modules, glossary entry, framework-map rows and measured old-literal wiring pointers; historical 135/136 specs and carriers remain read-only with statuses untouched (FR-014…FR-018).
8. Lifecycle and governance: Feature 137 rows and detail registered `Draft`, `Total Features` corrected to 130 (brief's 128→129 premise stale, A-18), commission fidelity and five-requirement containment claim recorded, requirements-stage evidence and wrap-up records landed (FR-019…FR-021, SC-008…SC-010).

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/137-file-spacetime-coordinate.md
- Requirements: .specify/specs/137-file-spacetime-coordinate/requirements.md
- Quality Checklist: .specify/specs/137-file-spacetime-coordinate/checklists/requirements.md
- Evidence: .specify/specs/137-file-spacetime-coordinate/test-evidence/（verbatim-check.txt / flow-class-lookup-before.txt / flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / decomposition-plan.txt / overlap.txt / measurements-2026-12-23.txt / candidate-binding.txt / scaffold.txt / requirements.jsonl）
- Evolved delivery surfaces (to be updated in later stages): shared/definitions/path-time-positioning-definitions.md (+ mirror); shared/declarations/facts/path-time-positioning.yaml (+ mirror); scripts/python/path-time-positioning.py (+ mirror); tests/contract/test_path_time_positioning_*.py (5) + tests/integration/test_path_time_positioning_init.py; .specify/glossary.md; shared/definitions/framework-map.md
- Predecessor (read-only): .specify/specs/135-path-time-positioning/；.specify/features/135-path-time-positioning.md；.specify/specs/136-sdd-loop-efficiency/；.specify/features/136-sdd-loop-efficiency.md

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-23 | requirements | Draft | FR-001…FR-022 / SC-001…SC-010 / Shared Strings 10 / A-01…A-18 / RS-001…RS-007 / EP-001…EP-007；`validate-requirements.py` status ok（0 error / 0 warning；401 行 / 32 definition rows / 10 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error / 0 advisory，fr=22 sc=10）；`decomposition-check --mode plan` decision=proceed（fr_count=22）；`overlap-check` decision=clear（无 delivery 声明；135/136 归属裁决交 plan）；E3 `not-run-docs-only`（stage_base=`2e4bfa60a04c8c64d2bbb38207c09878f55535fb`）；Feature 137 注册为 Draft（Total Features 129 → 130，校正 brief 陈旧 128→129）；`**Input**` 195 chars / 423 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`；135/136 状态未动；`PLAN-EDIT: none` |
