# Pre-change measurements — T001（2026-12-10，implement 起点）

**Tree**: worktree `123-commission-fidelity`，HEAD `d987b1e6ea20ad42017b76669d52bbefc7adf345`；E2 运行前 `git status --porcelain` 为空（干净树）。
**Purpose**: 在首次实现改动之前采集两项冻结读数（镜像基线复采 / 失败名基线），供后续相对判据（FR-027）使用。

## 1. 镜像基线复采（与 plan 阶段 dated record 对照）

- **command**：`python3 scripts/python/sync-mirrors.py --check --only shared`
- **reading**（2026-12-10 复采）：`scope --only: shared` / `ok    shared/ == .specify/shared/ (138 files, byte-identical)`；退出码 0。
- **对照**：plan 阶段 dated record（`research.md` M-05 / `plan.md` § Mirror Obligations，2026-12-10）同为 rc 0、138 文件逐字节一致——两读相同，本线镜像编辑前无漂移。
- **判据口径**：后续判据为「相对本基线无**新增**漂移」（FR-027），不以裸退出码或「全绿」作绝对判据。

## 2. 失败名基线（implement 入口冻结，E2 `baseline` 槽位）

- **路径与冻结动作**：按指针归 `skills/internal/implement-feature/SKILL.md` § Test runs（`--names-out <spec-dir>/baseline-failed.txt`，名称级比较 `comm -13`）；E2 槽位定义归 `skills/external/sdd-loop-driver/references/efficiency-model.md` § 2（implement 起点、首个任务前、全量恰一次）。
- **command**（本次实际执行，E2 `baseline` 槽，全量槽位恰一次）：
  `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/123-commission-fidelity/baseline-failed.txt`
- **reading**：退出码 1；两 pass 合计 failed=242（parallel pass 241 + serial-exception pass 1）、passed=10973（10956 + 17）、skipped=4；失败名单 242 条写入 `.specify/specs/123-commission-fidelity/baseline-failed.txt`；完整捕获（命令、完整输出、退出状态）见 `test-evidence/e2-baseline-run.txt`。
- **既有失败说明**：基线含实现前已存在的失败（如 `tests/contract/test_stateful_skill_surfaces.py::test_container_audit_zero_new_members`，失败原因与本特性无关：命中其它特性详情文件与 `channel-probe.py` 等既有成员漂移）。本线判据是「失败名相对该冻结基线零新增」，不是「全绿」。
- **测试副作用记录**：全量运行把追踪文件 `.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt` 重写（既有套件的 `specify init` smoke 副作用）；该改动已用 `git restore` 复原，不进入本线变更集。
- **E2 行（转交编排者写状态脊，本执行者不写脊）**：seq=1, slot=baseline, stage=implement, purpose=implement 起点全量失败名基线, trigger=implement-start, at=2026-12-10T05:59:56Z, command=上列命令, selection_basis=full-suite, rc=1, passed=10973, failed=242, failed_names_path=.specify/specs/123-commission-fidelity/baseline-failed.txt, evidence_ptr=.specify/specs/123-commission-fidelity/test-evidence/e2-baseline-run.txt。

## 3. 冻结文件读数

- `.specify/specs/123-commission-fidelity/baseline-failed.txt`：242 行，`LC_ALL=C sort -u` 形态（运行器写出）。
- 复算命令：`wc -l < .specify/specs/123-commission-fidelity/baseline-failed.txt`。
