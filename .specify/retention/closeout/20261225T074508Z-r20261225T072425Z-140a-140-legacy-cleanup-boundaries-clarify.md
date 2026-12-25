# Close-out Receipt — 140-legacy-cleanup-boundaries / clarify

- **Run**: `r20261225T072425Z-140a` · unit `/speckit.clarify` · stage `clarify`（写面 = requirements.md 澄清回写 + clarify 证据 + wrap-up 记账 + 本收据）
- **Receipt written at**: `20261225T074508Z`
- **Artifacts produced**: `.specify/specs/140-legacy-cleanup-boundaries/requirements.md`（`## Clarifications` 新增 `### Session 2026-12-25` 5 条 Q/A；模型区与 FR-005…FR-012 / FR-016 / FR-018 / FR-020、SC-006、A-05/A-07/A-08/A-12、Open Questions clarify 复核同步；FR 24 / SC 10 / A 15 计数不变；`**Input**` 逐字未改 100 chars / 202 UTF-8 bytes / SHA-256 `94348a6962325f37e7febf7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf`）、clarify 阶段证据 11 件（`test-evidence/{clarify-taxonomy-scan.txt, clarify-binding-rescan.txt, clarify-flow-class-lookup.txt, clarify-validator.txt, clarify-pre-analyze.txt, clarify-overlap.txt, clarify-reader-check.txt, clarify-verbatim-check.txt, clarify-docs-sync-eval.txt, clarify-gitignore-gate.txt, clarify.jsonl}`）— 已由 artifact commit `b1c7dca96c803b84c10a4f6a78b6537284b7dfff` 提交（12 files changed, 174 insertions(+), 29 deletions(-)）。
- **Records commit**: 本提交（一次运行恰一个 records commit；下表每条记录同乘该提交）。

## Covered records

| Record class | Path | Action | Read-rule owner |
|---|---|---|---|
| Run Determination | `.specify/session/20261225T074437Z-run-determination-speckit-clarify-r20261225t072425z-140a.md` | committed (new) | `.specify/scripts/python/run-determination.py` |
| Exec Quant | `.specify/exec-quant/records/20261225T074439662597Z-76074fea.json` | committed (new) | `.specify/scripts/python/exec-quant.py` |
| Feedback | `.specify/feedback/20261225T074456Z-speckit-clarify.md` | committed (new) | `.specify/scripts/python/feedback-utils.py` |
| This receipt | `.specify/retention/closeout/20261225T074508Z-r20261225T072425Z-140a-140-legacy-cleanup-boundaries-clarify.md` | committed | `.specify/shared/workflow/artifact-commit-step.md` § The `## Close-out` step |

## Adjudications written back (Session 2026-12-25, 5 rows)

1. **Q1 未登记/旧式分发 agent 判定边界**：规范化与比较纯词法（`abspath`+`normpath`、不做 `realpath`、不要求目标存在），`..` 按词法折叠，越出项目根即不属其内；`<project>/.specify/agents` 归属按路径段边界（同前缀兄弟目录如 `agents-other` 不属其内 → `symlink-target-mismatch`）；目录本身为 symlink 优先且不下降（其前缀下 manifest 条目不被考察/处置），目录内 symlink 仅在无 manifest 条目时判定；无 manifest 普通文件按目录模式大小写敏感、仅剥离规定后缀一次（`.claude/agents/` 与 `.opencode/agents/` 为 `.md`，`.github/agents/` 为 `.agent.md`）后以大小写敏感精确成员判定 slug 属于 28 项名册；manifest 条目优先（哈希不符/缺失 → `manifest-hash-mismatch` 即使 slug 在名册内；manifest 命中 symlink → `wrong-type` 不判 `removed-legacy-agent-symlink`）；自定义/名称不符 slug → `unregistered-agent-slug`（FR-005、FR-006、FR-007、SC-001）。
2. **Q2 清理后空目录 prune 契约**：成功处置集合 S = init 实际成功移除的 legacy 候选 ∪ migrate `--apply` 中 `status=done` 的 legacy `migration-residue` archive 条目；处置阶段结束后统一计算一次，S 去重取全部严格祖先，按深度降序（同深度按路径字典序）逐链自候选父目录向上尝试，同一目录只尝试一次、不做其它扫描；「因本次操作而变空」⇔「位于 S 严格祖先链上且此刻为空」；逐级 `lstat` 真实目录 + `rmdir` 成功 + 位于 `.claude` / `.github` / `.opencode` 产品根之内（含产品根），产品根之上的项目根即停；单链非空/symlink/`rmdir` 失败立即停链保留目录、不递归强制、不影响其它链；dry-run 零写入且绝不 prune；归档目录 `.specify/` 下不受影响；仅既有 138 契约测试「legacy 容器目录保留」断言按取代关系重钉，用户内容零触碰与保留项断言不变（FR-012、FR-013、FR-017、FR-020、SC-004、SC-005、SC-006）。
3. **Q3 ignore / 兼容别名门控**：`.claudeignore` 与 `.copilotignore` 各自只比对本路径族退役摘要集合（不跨族匹配），共用 `removed-ignore-file` kind 由 `{path, kind}` 的 path 区分；四条指令别名普通文件门控的参考 `<project>/.specify/instructions.md` MUST 为 lstat 普通文件且可读（非 symlink/非目录），全量字节逐字节相等（无大小上限、不截断、不做编码/换行归一化、无最小长度门槛）；参考缺失/为 symlink/为目录/不可读或别名读取失败 → `digest-mismatch`；别名目录/其它非普通非 symlink → `wrong-type`；symlink 分支优先且既有精确目标门控不变；三组 skills 别名非 symlink 形态一律保留报 `wrong-type`、内容零触碰不下降（FR-008、FR-009、FR-010、FR-011、SC-002、SC-003）。
4. **Q4 保留/冲突项 reason 闭集、owner 与上报**：reason 闭集维持五值（既有四 + `unregistered-agent-slug`）；指令别名内容不符复用 `digest-mismatch` 不另创 reason；自定义/名称不符 slug 统一 `unregistered-agent-slug`；`kind`/`reason` 闭集字面量与名册、摘要、模式同归 `OBSOLETE-ASSET-REGISTRY` 授权区（现授权区外的 `_LEGACY_ASSET_KINDS` 在实施时纳入该区，`reason` 闭集常量同区定义，常量命名/分组归 plan）；保留项复用既有通道与形态：init 每条 `"<path> (<reason>)"` 进入 `summary.preserved` 与终端输出，migrate 每条 `"legacy-preserved: <path> (<reason>)"` 进入 plan `notes` 与 receipt `notes`（不新增 receipt 字段），均按 `(path, reason)` 升序且同一路径至多一条；render manifest 非法键不属该闭集，沿用既有 `rejected:` attention / refuse 通道且不计入保留计数（FR-003、FR-016、FR-018、SC-006）。
5. **Q5 clarify 阶段边界与门禁**：只改 requirements.md 与 clarify 证据/wrap-up 记录；不改 plan-owned 文件、不跑测试套件（不 `--full`）、不写主仓/他线/状态脊、不 push/切分支/建删 worktree，`PLAN-EDIT: none`；`flow-class-check.py --action lookup` 本阶段只读一次并复用（`execution` / `-` / `source=declaration`）；回写后复跑并留证 `validate-requirements.py`、`pre-analyze-check.py --stage requirements`、`overlap-check.py`（必须 `decision=clear`）；`**Input**` 逐字并复算入 `clarify-verbatim-check.txt`；E3 `clarify.jsonl` 记 `not-run-docs-only` 六字段（`stage_base` = 提交前 HEAD `8e67f49cf2a7942660bec348abdef580d6422a34`）；wrap-up 记录齐备后提交；并发读数 `requested=24` / `effective=1` / `effective_reason=single-unit`；Q-01、Q-02 维持 `deferred`（plan-owned）。

## Gate readings

- `validate-requirements.py`: status ok; 7 checks pass; `0 error(s), 0 warning(s)`; scanned 414 lines, 34 definition rows, 0 shared strings; rc 0.
- `flow-class-check.py --action lookup`: flow_class=execution; flow_type=-; source=declaration; marker=null; rc 0（阶段起始一次读取，全部判定复用）.
- `pre-analyze-check.py --stage requirements`: decision=pass; errors=0 / advisories=0 / waived=0; fr=24 sc=10; rc 0.
- `overlap-check.py --spec-dir .specify/specs/140-legacy-cleanup-boundaries --repo .`: decision=clear; checked=1; overlaps=0; note "current feature has no declaration artifact"; rc 0.
- `doc-consistency-check.py --faces reader`: reader=not-applicable; files_scanned=2; findings=0; rc 0.
- Verbose counts: FR 24 / SC 10 / Assumptions 15 / Edge Cases 13 / User Stories 6 / Acceptance Scenarios 21 / definition rows 34 / Clarifications session rows 5 / file lines 414.
- Verbatim: `**Input**` payload 100 chars / 202 UTF-8 bytes / SHA-256 `94348a6962325f37e7febf7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf`（三项全等，与 brief §1 canonical repr 比对）.
- Binding rescan: Feature 140 keep; 134 data rows = `**Total Features**: 134`; 140 Draft; 138/139/114 Ready for Review untouched; no plan-owned files.
- gitignore-gate `classify`: 12/12 candidates `intended`; `untracked-unignored-outside-candidates` 0; 47 pre-existing `tracked-ignored` findings untouched.

## Deviations

1. run-determination 未获得 session/token/elapsed 源参数（驱动派发载荷未携带），四量按引擎读数记 `not_evaluated`（token/elapsed `source_unavailable`；artifact_correctness `no_declared_checks`；satisfaction `pending_next_turn`）；未虚构数值；`change_point: cp-r20261225T072425Z-140a clean=false findings=4`；feature=`140-legacy-cleanup-boundaries` / feature_id=`140` 已归因。
2. exec-quant 记录 `run_id_resolution=explicit`（`--run-id r20261225T072425Z-140a`）；质量字段按引擎读数 `not_evaluated`，未虚构。
3. feedback record 返回 `should_prompt: true`（`count_since_submission=1022`, `open_count=163`, `threshold=10`, `prompt_count=163`, `prompt_basis=open`, `framework_hat=true`）；run-determination 的 routing bit `passive_trigger.trigger_feedback=false`，按 `feedback-step.md` § Run Determination 的 composition 规则两布尔须同真才触发 step 6 通知，本次 composition 为 false，因此未向用户呈现通知；无论哪种读法均为非阻塞、未暂停、未自动传输。
4. E3 `not-run-docs-only` 沿用 docs-only 判据并取 clarify stage_base=`8e67f49cf2a7942660bec348abdef580d6422a34`（artifact commit 前 HEAD）；未运行测试套件、未使用 `--full`；证据在 `test-evidence/clarify.jsonl`（六字段齐备）。
5. `overlap-check.py` 在 clarify 阶段无 delivery 声明（`feature-ref.md`/`tasks.md`/`plan.md` 属 plan-owned 尚未生成），工具按契约输出 `decision=clear` / `current_paths=0`；与既有特性交付面的重叠归属明确留给 plan Fact Impact Sweep（记录于 `test-evidence/clarify-overlap.txt`，未静默）。
6. same-author detection（objective-analysis-gate）不触发：requirements.md 由前序 requirements 阶段执行（不同 agent/进程）撰写，独立 authorship 已提供 fresh context；coverage scan 采用直接有界读取并记录于 `test-evidence/clarify-taxonomy-scan.txt`，无需子代理派发；5 项残余欠指定均在闭集内裁决，answer space 有界、未升级 `/speckit.interview`。
7. gitignore-gate 首跑出现 1 条 `untracked-unignored-outside-candidates`——来源是本轮重定向用的临时 stderr 文件 `.specify/specs/140-legacy-cleanup-boundaries/test-evidence/.clarify-gitignore-gate.err`（candidate 清单外）；该临时文件已删除并以变量收集方式复跑，最终 `test-evidence/clarify-gitignore-gate.txt` 为干净读数（12 intended / 0 outside / 47 既有 tracked-ignored）。
8. Token Reflection：本次运行以目标行段 Read/Grep 与单个 Python 字段投影为主（features.md 首次输出曾超出工具预览，随后改用字段投影，未再整行注入）；确定性门由程序判定；未发现需新增的 token-efficiency 问题条目；精确 token 计数无源，未编造数值（feedback optimization point 已带 `token-efficiency` 标记）。
9. Docs Sync Eval：clarify 仅更新规格/证据，未修改 `docs/`（文档面收敛属 plan/implement 交付面）；评估结果 `无需记录`（`test-evidence/clarify-docs-sync-eval.txt`）。
10. Q-01（契约/测试/文档 pin 精确清单）与 Q-02（升级/迁移文档覆盖）维持 `deferred`（plan-owned）；授权区新常量的命名与分组等配置细节亦归 plan；`PLAN-EDIT: none`。
11. 138 FR-005 取代关系导致的「legacy 容器目录保留」既有契约断言重钉边界已在 Q2/FR-017/FR-020/SC-006 写清（仅该目录保留断言改为 prune 规则断言，用户内容零触碰/保留项/候选判定断言不变）；澄清阶段零源码/测试改动，重钉归 implement。
12. 写入隔离：仅本线 worktree；主仓 `/storage/project/cloud-native-ai/spec-kit`、他线 worktree、状态脊、历史档案未写未改；未 push、未切分支、未建删 worktree；未 `git add -A`/`.`；artifact commit 删除审计为空；工作树中既有脏文件未被触碰。
13. 并发读数：本阶段单单元执行，`requested=24` / `effective=1` / `effective_reason=single-unit`。
14. 生命周期落账：clarify 不改 `.specify/features.md` / `.specify/features/140-legacy-cleanup-boundaries.md`（沿用 requirements 阶段 Draft / Total Features 134；139/138 先例为 clarify 只改 requirements.md + 证据）；`requirements.md` 保持 `Status: Draft`（authoring annotation）。

## Report

| Field | Content |
|-------|---------|
| receipt | `.specify/retention/closeout/20261225T074508Z-r20261225T072425Z-140a-140-legacy-cleanup-boundaries-clarify.md` |
| records commit | 本提交 |
| merge | `not-run` — 线分支 `140-legacy-cleanup-boundaries` 的合并归驱动后续流程；本阶段只推进 clarify |
| push targets | skipped — 派发指令：不 push |
| deviations | 见上节（十四条，均具名） |
| failure | none |
