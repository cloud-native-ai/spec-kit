# Feature Detail: Legacy Cleanup Boundaries（遗留清理边界补齐）

**Feature ID**: 140
**Name**: Legacy Cleanup Boundaries（遗留清理边界补齐）
**Description**: 补齐 Feature 138 之后已移除产品（claude / copilot / opencode）遗留物清理的四类边界缺口：未登记/旧式分发的 removed-product agent 残留（仅框架可证明归属的两类——旧式 symlink 分发目标落在 `.specify/agents/` 内、名册 slug 命中的未登记框架模板渲染文件；manifest 哈希不符、自定义 slug、非普通形态保留上报）、清理后空目录自底向上安全 prune（含 `.claude` / `.github` / `.opencode` removed 产品根，不越过项目根；显式取代 138 FR-005 的不删目录限制）、旧版 `.claudeignore` 历史两版摘要集合、`.copilotignore` 历史两版摘要门控与普通文件形态兼容别名内容门控（四条指令别名字节等于 `.specify/instructions.md` 才清理；三组 skills 别名非 symlink 形态保留）。保持单一决策函数同源、闭集 kind/reason 与字面量授权区单一 owner、init 删除 / migrate dry-run 零写入 / apply archive-first / 幂等、用户内容零触碰与历史 dated 记录只读。
**Status**: Implemented
**Created**: 2026-12-25
**Last Updated**: 2026-12-25（analyze 落账：7 轮分析收敛（round-01…07）；最终 round-07 ledger 93 行 = 33 fixed / 59 open / 1 rejected（open CRITICAL/HIGH = 0）；7 次 repair 提交（f694cd411 / 4c9563d4a / ba9fe75f7 / 08b7f200f / 2526159ec / f695ea880 / 945dc8421）修复全部 confirmed C/H；analyze-report-check round-01…07 全 status=ok（0 error / 0 warning）；E3 not-run-docs-only；门 PASS；状态保持 Planned、Total Features 134 不变）2026-12-25（tasks 落盘：tasks.md 56 任务行（Setup 5 / Foundational 5 / US1 6 / US2 6 / US3 7 / US4 10 / US5 7 / US6 4 / Polish 6）；Tests Mode ON（宪法 IV，先红后绿）；36 条款 [green:] 认领（legacy-candidate-boundaries C-01…C-13 ×13、legacy-disposal-and-prune C-14…C-27 ×14、legacy-guards-and-sync C-28…C-36 ×9；零重复、每契约行序严格递增）；Plan-Derived Coverage 21 行（EAS 18 成员 + Fact Impact Sweep 3 affected unique paths）；coverage-baseline 冻结 787 行（2 header + 785 names，base-sha d1f2aab7efc6）；validate-tasks PASS 0 error / 0 warning（task_rows=56 / green_claims=36）；decomposition-check --mode tasks proceed（fr=24 task=56，ceilings 120/160）；pre-analyze-check --stage tasks pass（0 error / 44 预期 missing-path advisory）；account-clause-coverage status ok（claimed 36 / FR 24/24 / uncovered-beyond-baseline 0）；flow-class execution / - / source=declaration；E3 not-run-docs-only（stage_base=d1f2aab7efc6）；状态保持 Planned、Total Features 134 不变；PLAN-EDIT: none）2026-12-25（plan 落盘：plan.md / research.md / data-model.md / 3 contracts C-01…C-36 / quickstart.md / feature-ref.md；EAS 18 成员；Fact Impact Sweep F-1…F-12（affected: 3 unique paths / 8 fact classes）；同作者审计 A/B；overlap 28 条裁决；确定性门；两载体 Draft → Planned、Total Features 保持 134；PLAN-EDIT: plan-owned 新建（正常））2026-12-25（requirements 落盘：FR-001…FR-024 / SC-001…SC-010 / A-01…A-15 / RS-001…RS-004 / EP-001…EP-006；闭集 kind 七值（既有四 + `removed-legacy-agent-symlink` / `removed-unregistered-agent-render` / `removed-compat-alias-file`）、reason 五值（既有四 + `unregistered-agent-slug`）、28 项框架模板 slug 名册 dated 快照与四摘要历史核验；空目录 prune 规则与 138 FR-005 显式取代边界；`**Input**` 逐字承载 100 chars / 202 bytes / SHA-256 `94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf`；`validate-requirements.py` status ok 0 error / 0 warning（403 行 / 34 definition rows / 0 shared strings）；`flow-class-check.py --action lookup` execution / - / source=declaration；`pre-analyze-check.py --stage requirements` pass（0 error / 0 advisory）；`decomposition-check.py --mode plan` proceed（fr_count=24）；`overlap-check.py` clear；E3 `not-run-docs-only`；Total Features 133 → 134；既有 138/139/114 等行状态未动；`PLAN-EDIT: none`）2026-12-25（implement 收口：pkg1–pkg6 T001–T056 全完成；EAS 交付 6 成员 + 新守卫 12+3 节点 + 重钉契约 + fixtures + migrate.md 同步；quickstart S-1…S-10 实测（S-10 residual 0）；verification SC-001…SC-010 pass（final 7/7）+ smoke rc0（12 passed）+ red-run 三块 + GATE-1…GATE-6 PASS；GATE-7 候选树 C 38eb8139a closure accept（claimed_status=Planned，final_path 7/7，reasons=[]）→ 单一 close-out 提交两载体同趟 Planned→Implemented；Total Features 134 不变；138/139/114 Ready for Review 未动；PLAN-EDIT: none）

**Readers**: spec-kit 维护者、框架代理与贡献者（需要核定遗留清理边界闭集、实现/评审相应代码与测试者）、以及需要核对 Feature 140 的清理边界、138 FR-005 取代关系与阶段证据的下游项目读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定。
**Reading scenario**: 当需要核对 Feature 140 的四类清理边界、闭集 kind/reason 与判定优先级、名册/摘要单一来源、空目录 prune 边界、138 FR-005 取代声明、生命周期状态或 requirements 阶段证据时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `140-legacy-cleanup-boundaries` (2026-12-25, fixed identity 140 / slug `legacy-cleanup-boundaries`, base `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`).

Motivation: Feature 138 removed claude / copilot / opencode support and wired four legacy candidate kinds (`removed-command` / `removed-compat-symlink` / `removed-ignore-file` / `removed-rendered-agent`) into the shared obsolete-asset decision function and `specify migrate` (archive-first). Real legacy workspaces still expose four boundary gaps: (1) removed-product agent directories may hold legacy symlink-distribution residue or unregistered framework-template renders that no manifest entry records; (2) legacy disposal leaves empty ancestor directories (including empty removed-product roots) behind; (3) only the latest `.claudeignore` template digest is accepted; (4) `.copilotignore` is not covered at all and the four instruction compatibility aliases are only cleanable when they are symlinks. The 2026-12-25 user commission selects all four gaps, with the constraints "unregistered old agents only when framework-provable ownership" and "empty directories cleaned up to the removed product root". Feature 140 turns that commission into closed kind/reason domains, a pinned 28-slug framework Agent template roster, exact historical digest sets with source commits, deterministic precedence tables, a safe bottom-up empty-directory prune rule, and an explicit supersession of the 138 FR-005 directory clause. The requirements stage is docs-only: it authors the specification, checklist, feature carriers (Draft) and dated evidence; implementation and test/doc sync belong to later stages.

## Latest Review

Requirements 阶段（2026-12-25，无人值守自裁决；线 `140-legacy-cleanup-boundaries`；run `r20261225T072425Z-140a`）：

- **委托逐字承载**：`**Input**` 精确承载 brief §1 用户原文（100 字符 / UTF-8 202 字节 / SHA-256 `94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf`），复算见 `test-evidence/verbatim-check.txt`（FR-001、SC-008）。
- **未登记/旧式分发 agent 残留（US1）**：限定框架可证明归属两类——旧式 symlink 分发残留（目录本身/目录内 symlink，目标规范化落在 `<project>/.specify/agents/` 内，含悬空）与名册 slug 命中的未登记框架模板渲染文件（目录模式 `.claude/agents/<slug>.md` / `.github/agents/<slug>.agent.md` / `.opencode/agents/<slug>.md`）；manifest 条目优先（哈希不符保留 `manifest-hash-mismatch`，slug 在名册内也不删）、自定义 slug/名称不符保留 `unregistered-agent-slug`、无合法 manifest 条目且非非法 manifest 键靶向的非普通形态保留 `wrong-type`、目录 symlink 不下降（FR-004…FR-007、SC-001）。
- **旧版 ignore 与普通文件别名（US2）**：`.claudeignore` 历史两摘要（`a2320c30…`、`b3f7e23d…`）与 `.copilotignore` 历史两摘要（`c6e084bf…`、`d8649c3f…`）均入 `removed-ignore-file` 摘要门控；四条指令别名普通文件字节等于 `.specify/instructions.md` 才为 `removed-compat-alias-file`，否则保留 `digest-mismatch`/`wrong-type`；三组 skills 别名非 symlink 形态一律保留；既有七条 symlink 精确目标门控不变（FR-008…FR-011、SC-002、SC-003）。
- **清理后空目录 prune（US3）**：仅对成功处置的 legacy 候选祖先目录自底向上 prune，真实目录且已空且位于产品根内时 MUST 移除（`rmdir` 失败按停止语义保留目录），可越过并移除空 `.claude` / `.github` / `.opencode` 产品根，不越过项目根；非空/symlink/用户设置（`settings.local.json`）/用户文件/`.qoder/`/`.dsh/`/无关空目录/归档目录零触碰；dry-run 零写入、apply archive-first（FR-012…FR-014、SC-004、SC-005）。
- **同源与单一来源（US4/US5）**：新旧候选全部落在同一决策函数，init/migrate 同源、migrate 并集去重；字面量清单只在 `OBSOLETE-ASSET-REGISTRY`；保留项闭集 reason 确定性排序非阻塞点名；显式取代 138 FR-005 的「仅 unlink 不删目录」限制（138 文件只读不改）；文档/测试同步归下游（FR-002、FR-003、FR-015…FR-020、SC-005…SC-007）。
- **生命周期与证据（US5/US6）**：两载体 `Draft`、`Total Features` 133 → 134、其他既有行状态未动；`PLAN-EDIT: none`；历史核验读数（28 slug 名册、9c5b 渲染命名与 manifest 0 条目、0d7519521 删除 75 条 manifest 条目（100 → 25）、四摘要来源 commit、旧 symlink 实现）落 `test-evidence/history-verification.txt`；E3 `not-run-docs-only`。
- **门读数**：`validate-requirements.py` status ok（0 error / 0 warning；403 行 / 34 definition rows / 0 shared strings）；`flow-class-check.py --action lookup` → `execution` / `-` / `source=declaration`（声明前脚手架占位读数为 `declaration-malformed`，记于 `test-evidence/flow-class-lookup-before.txt`）；`pre-analyze-check.py --stage requirements` decision=pass（0 error / 0 advisory）；`decomposition-check.py --mode plan` decision=proceed（fr_count=24）；`overlap-check.py` decision=clear（当前无 delivery 声明；跨特性重叠归属交 plan Fact Impact Sweep）。

Tasks 阶段（2026-12-25，无人值守；线 `140-legacy-cleanup-boundaries`；run `r20261225T072425Z-140a`）：

- **任务清单**：`tasks.md` 落盘 56 任务行（Setup 5 / Foundational 5 / US1 6 / US2 6 / US3 7 / US4 10 / US5 7 / US6 4 / Polish 6）；Tests Mode ON（宪法 IV，先红后绿）；36 条款 `[green:]` 认领（candidate 13 / disposal 14 / guards 9，零重复且每契约行序严格递增）；Plan-Derived Coverage 21 行（EAS 18 固定成员 + Fact Impact Sweep 3 affected unique paths）。
- **测试与红跑**：Foundational T006 fixture 扩展、T007 `tests/contract/test_legacy_cleanup_boundaries_contract.py`（12 具名节点）、T008 `tests/contract/test_legacy_cleanup_single_source_guard_contract.py`、T009 既有 legacy 契约重钉；T010 红跑记录三块（`new guard T007` / `new guard T008` / `re-pinned test T009`）；实现编辑在红跑屏障之后；单源守卫含临时副本变异演练。
- **覆盖与门读数**：`coverage-baseline.txt` 冻结 787 行（2 header + 785 names，base-sha `d1f2aab7efc6`）；`validate-tasks` PASS（0 error / 0 warning，task_rows=56）；`decomposition-check --mode tasks` proceed（fr=24 task=56，ceilings 120/160）；`pre-analyze-check --stage tasks` pass（0 error / 44 预期 missing-path advisory）；`account-clause-coverage` status ok（claimed 36 / FR 24/24 / uncovered-beyond-baseline 0）；`flow-class` execution / - / source=declaration；E3 `tasks.jsonl` `not-run-docs-only`（stage_base=`d1f2aab7efc6`）；未运行测试套件、未使用 `--full`；`PLAN-EDIT: none`。
- **拆包建议**：6 个 WP（T001–T010 10 / T011–T022 12 / T023–T029 7 / T030–T039 10 / T040–T050 11 / T051–T056 6，最大 12 ≤16）；仅 Setup T002–T005 为并行波，其余因共享 `src/specify_cli/__init__.py` 与证据链串行。

## Key Changes

1. Requirements artifact landed: `.specify/specs/140-legacy-cleanup-boundaries/requirements.md` — FR-001…FR-024 / SC-001…SC-010 / A-01…A-15 / RS-001…RS-004 / EP-001…EP-006 / 6 user stories / 21 acceptance scenarios; Flow Class `execution`; commission original preserved verbatim in `**Input**`.
2. Closed cleanup boundary model: candidate kind closed set extended from existing four to seven (`removed-legacy-agent-symlink`, `removed-unregistered-agent-render`, `removed-compat-alias-file`); preservation reason closed set extended from existing four to five (`unregistered-agent-slug`); candidate/preserved records `{path,kind}` / `{path,reason}` sorted deterministically and mutually exclusive (FR-003).
3. Framework Agent template roster: single runtime owner constant pinned in `OBSOLETE-ASSET-REGISTRY`, sourced from all-history union of `.specify/agents/templates/*.agent.md` (28 slugs, independently verified against brief); per-directory render filename patterns pinned from 9c5b6398f evidence (FR-004, FR-006).
4. Removed-product agent dirs: legacy symlink residue (directory itself or direct child symlink targeting inside `<project>/.specify/agents/`, dangling by normalized link text) and unregistered roster-slug regular renders become framework-provable candidates; manifest precedence, `manifest-hash-mismatch`, custom slug preservation, wrong-type preservation for no-valid-manifest non-illegal-key-targeted other forms, directory-symlink non-descent, and target zero-touch (FR-005…FR-007).
5. Historical ignore digests and plain-file aliases: `.claudeignore` accepts both historical template digests; `.copilotignore` digest-gated as `removed-ignore-file`; four instruction aliases as regular files accepted only when byte-identical to `.specify/instructions.md`; three skills aliases in non-symlink form always preserved; existing seven exact-target symlink gate unchanged (FR-008…FR-011).
6. Safe empty-directory prune: bottom-up removal of ancestors that became empty due to disposed legacy candidates only; real empty directories, inclusive of removed product roots `.claude` / `.github` / `.opencode`; project root, non-empty dirs, symlinks, user settings, active tool dirs, unrelated empty dirs and archive dirs untouched; dry-run zero writes (FR-012, FR-013).
7. Explicit supersession of 138 FR-005's "unlink only, no directory deletion" clause for the legacy candidate set, while all other 138 FR-005 semantics and existing obsolete kinds stay unchanged; 138 requirements file remains read-only (FR-017).
8. Lifecycle and stage boundaries: requirements stage docs-only; Feature 140 Draft carriers and `Total Features` 133 → 134 in the same pass; reuse-first adjudication recorded (new standalone Feature; 138 predecessor); deterministic gates, E3 `not-run-docs-only`, docs-sync evaluation and full wrap-up recorded; `PLAN-EDIT: none` (FR-019…FR-024).

## Planned Delivery

- **Expected artifact set**: `.specify/specs/140-legacy-cleanup-boundaries/plan.md` § `### Expected Artifact Set` — form `standard`
- **Fact impact sweep**: `.specify/specs/140-legacy-cleanup-boundaries/plan.md` § `## Fact Impact Sweep` — `affected: 3 unique paths / 8 fact classes`

## Implementation Notes

- 本阶段为文档型阶段：E3 `not-run-docs-only`（六字段见 `test-evidence/requirements.jsonl`），未运行测试套件、未使用 `--full`；`PLAN-EDIT: none`。
- 全部闭集取值域与判定优先级以 `requirements.md` § 清理边界模型 为唯一声明 owner；运行期字面量（名册、摘要、模式、kind/reason）只落在 `src/specify_cli/__init__.py` 的 `OBSOLETE-ASSET-REGISTRY` 授权区；下游 plan/tasks/implement 与测试按路径引用，不得另立第二份清单或数据文件。
- 28 项名册与四份历史摘要已用本地 git 只读复核（`test-evidence/history-verification.txt`）：28 slug 与 brief 列表逐项相等；`.claudeignore` / `.copilotignore` 全历史各恰 2 个摘要；`9c5b6398f` 三类 agent 目录各 25 文件且该树 manifest 对三目录 0 条目；`0d7519521` 一次删除 75 条其它工具 manifest 条目（100 → 25，`.claude/agents`/`.github/agents`/`.opencode/agents` 各 25 条；`--numstat` 5/305 为增删行数），复测见 `test-evidence/analyze-repair-r1-count-recheck.txt`。
- 目录本身为 legacy symlink 时不得下降或按 manifest 条目处置该前缀下的文件，避免穿过 symlink 删除 `.specify/agents/` 内框架文件（FR-005、FR-007、A-06）。
- `**Input**` 的逐字节保真由 `test-evidence/verbatim-check.txt` 复算锁定（100 chars / 202 bytes / SHA-256 `94348a69…`），clarify/plan 阶段不得改写。
- Feature reuse-first 裁决：四类清理边界与闭集扩展不由既有 Feature 拥有，按固定身份新建 Feature 140；Feature 138 作为前序被引用且其文件保持只读；不修改 138/139/114 等既有行状态。
- 并发读数：本阶段单单元执行，`requested=24` / `effective=1` / `effective_reason=single-unit`。

## Future Evolution Suggestions

- 若未来发现更多历史模板/ignore 摘要版本，按新特性或明确变更扩展 `OBSOLETE-ASSET-REGISTRY` 闭集并保留既有 dated 核验记录，不改写历史读数。
- 新增守卫可把「单一来源名册/摘要/模式」检查固化为漂移守卫，持续捕获授权区外的第二份副本。
- 下游实现可把 prune 规则与 archive-first 的恢复路径校验收敛到共享测试夹具，供后续生命周期/迁移特性复用。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/140-legacy-cleanup-boundaries.md
- Requirements: .specify/specs/140-legacy-cleanup-boundaries/requirements.md
- Quality Checklist: .specify/specs/140-legacy-cleanup-boundaries/checklists/requirements.md
- Evidence: .specify/specs/140-legacy-cleanup-boundaries/test-evidence/（verbatim-check.txt / requirements-validator.txt / flow-class-lookup-before.txt / flow-class-lookup.txt / pre-analyze.txt / decomposition-plan.txt / overlap.txt / history-verification.txt / candidate-binding.txt / dirty-file-baseline.txt / scaffold.txt / docs-sync-eval.txt / gitignore-gate.txt / requirements.jsonl）
- Predecessor spec (read-only): .specify/specs/138-agent-support-rebalance/requirements.md (FR-005)
- Predecessor feature detail (read-only): .specify/features/138-agent-support-rebalance.md
- Framework surfaces for later stages (not edited here): `src/specify_cli/__init__.py`（`OBSOLETE-ASSET-REGISTRY` 与 legacy 决策/处置函数）、相关契约/守卫测试/文档

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-25 | requirements | Draft | FR-001…FR-024 / SC-001…SC-010 / A-01…A-15 / RS-001…RS-004 / EP-001…EP-006；`**Input**` 100 chars / 202 bytes / SHA-256 `94348a69…`；validator ok 0/0（403 行 / 34 definition rows / 0 shared strings）；flow-class execution / - / source=declaration；pre-analyze --stage requirements pass（0 error / 0 advisory）；decomposition --mode plan proceed（fr=24）；overlap clear；E3 not-run-docs-only；Total Features 133 → 134；既有行状态未动；`PLAN-EDIT: none` |
| 2026-12-25 | plan | Planned | 设计 bundle 落盘：`plan.md`（26 Pass Constitution Check；6 条 Decision Tensions T-001…T-006；EAS 18 成员；Fact Impact Sweep F-1…F-12；EP-001…EP-006）+ `research.md`（M-01…M-16 / R-01…R-12）+ `data-model.md`（E-01…E-12 / I-01…I-16 / V-01…V-20）+ 3 contracts 36 条款 C-01…C-36 + `quickstart.md`（S-1…S-10）+ `feature-ref.md`；同作者审计 A/B；overlap 28 条裁决；确定性门全绿；两载体 Draft → Planned、Total Features 保持 134；`PLAN-EDIT: plan-owned 新建（正常）` |
| 2026-12-25 | tasks | Planned | tasks.md 56 任务行（Setup 5 / Foundational 5 / US1 6 / US2 6 / US3 7 / US4 10 / US5 7 / US6 4 / Polish 6）；Tests Mode ON（宪法 IV）；36 条款 [green:] 认领（13/14/9 零重复行序单调）；Plan-Derived Coverage 21 行（EAS 18 + affected 3）；coverage-baseline 冻结 787 行（base-sha d1f2aab7efc6）；validate-tasks PASS 0/0；decomposition proceed（fr=24 task=56）；pre-analyze --stage tasks pass（0 error / 44 预期 missing-path advisory）；account-clause-coverage status ok（claimed 36 / FR 24/24 / beyond-baseline 0）；flow-class execution / - / source=declaration；E3 not-run-docs-only；状态保持 Planned、Total Features 134 不变；PLAN-EDIT: none |
| 2026-12-25 | implement | Implemented | pkg1–pkg6 T001–T056 全完成（56/56）；EAS 交付 6 成员 + 新守卫 12+3 节点 + 重钉契约 + fixtures + migrate.md 同步；quickstart S-1…S-10 实测（S-10 residual 0）；verification SC-001…SC-010 pass（final 7/7）+ smoke rc0（12 passed）+ red-run 三块 + GATE-1…GATE-6 PASS；GATE-7 候选树 C 38eb8139a closure accept（claimed_status=Planned，final_path 7/7，reasons=[]）→ 单一 close-out 提交两载体同趟 Planned→Implemented；Total Features 134 不变；138/139/114 Ready for Review 未动；PLAN-EDIT: none |
