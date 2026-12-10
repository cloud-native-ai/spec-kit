# Quickstart — Commission Fidelity（委托保真）：线后落位运行手册

**Feature**: 123-commission-fidelity → Feature 123 Commission Fidelity（委托保真）
**Stage**: plan (Phase 1) · **Date**: 2026-12-10

本文件服务**线后**一个干净上下文子代理：它以本线产物为输入执行 `/speckit.constitution`，把「Commission Fidelity（委托保真）」从「待落位原则草案」落到 `.specify/constitution.md`。本文件只给出入参与期望，不改写任何裁决权。

场景约定：每条命令标注执行状态。**executed（2026-12-10）** = 本阶段在 plan 树上实跑并粘贴真实输出；**disclaimed** = 本线不执行（落位尚未发生 / 文件尚未实现），逐例列出所依赖的前提（premises），由落位运行或 review 阶段按前提重测。

## S-1 — 组装交接入参（executed）

落位运行的入参有三件：草案逐字文本、owner 文档路径、A-08 的编号与版本裁决权。以下命令在本阶段实跑，用于确认入参可定位。

1. 定位草案节（executed）：

   ```bash
   grep -n '^## 待落位原则草案' .specify/specs/123-commission-fidelity/requirements.md
   ```

   实测输出（2026-12-10）：

   ```text
   46:## 待落位原则草案：XXV. Commission Fidelity（委托保真）
   ```

   该节（从 `## 待落位原则草案` 到下一个 `## ` 标题之前）即落位运行的**原则文本来源**；实测该节 17 行、零表行、含 owner 指针（见第 3 条）。

2. owner 文档路径的存在性（executed；本阶段为预期缺失）：

   ```bash
   test -e shared/definitions/commission-fidelity-definitions.md; echo "exit=$?"
   ```

   实测输出（2026-12-10，本线实现前）：

   ```text
   exit=1
   ```

   前提（premises）：`shared/definitions/commission-fidelity-definitions.md` 由本线 implement 阶段落盘并经 `sync-mirrors.py --write --only shared` 生成镜像；落位运行开始前该检查必须输出 `exit=0`，否则入参不成立、落位 MUST NOT 开始。

3. 草案节的指针与零表行（executed，内联脚本）：

   ```bash
   python3 - <<'EOF'
   from pathlib import Path
   t = Path(".specify/specs/123-commission-fidelity/requirements.md").read_text(encoding="utf-8")
   i = t.index("## 待落位原则草案"); j = t.find("\n## ", i+3)
   sec = t[i:] if j < 0 else t[i:j]
   print("table_rows=%d" % len([l for l in sec.splitlines() if l.strip().startswith("|")]))
   print("has_owner_pointer=%s" % ("shared/definitions/commission-fidelity-definitions.md" in sec))
   EOF
   ```

   实测输出（2026-12-10）：

   ```text
   table_rows=0
   has_owner_pointer=True
   ```

4. 镜像基线与 owner 对（executed，本线编辑前基线）：

   ```bash
   python3 scripts/python/sync-mirrors.py --check --only shared; echo "rc=$?"
   ```

   实测输出（2026-12-10）：

   ```text
   scope --only: shared
   ok    shared/ == .specify/shared/ (138 files, byte-identical)
   rc=0
   ```

   **A-08 裁决点**：草案编号 `XXV` 只是草案编号，不构成编号预留。落位运行 MUST 自行裁决最终编号与 `x.y.z.ddd` 版本（新增一条原则的缺省类别是 MINOR）；本文件与 owner 文档都不携带裁决结果。

## S-2 — 执行 `/speckit.constitution`（disclaimed：落位尚未发生）

入参（按 FR-028 的交接契约）：

- **草案逐字文本** = S-1 第 1 条定位到的节（六条义务项 + Rationale，逐字，不精化）；
- **owner 文档路径** = `shared/definitions/commission-fidelity-definitions.md`（+ 镜像）；
- **裁决权** = 最终编号、`x.y.z.ddd` 版本与模板同步的处置权归本次落位运行。

期望的落位变更（每一条都依赖前提，逐例列出）：

1. **live 宪法新增原则**（disclaimed）。
   premises：`/speckit.constitution` 的 Amendment Procedure；当前 live 宪法为 v1.21.0、24 条原则（`research.md` M-07）；新原则进入 Core Principles 且标题含 `Commission Fidelity`。
   期望：`.specify/constitution.md` 出现恰一条标题含 `Commission Fidelity` 的原则；版本按 MINOR 推进；文件头部追加 Sync Impact Report 区块。
2. **Sync Impact Report 回指来源**（disclaimed）。
   premises：本仓落位惯例（既有各 Sync Impact Report 区块的构成）；本规格与 owner 文档已提交。
   期望：新区块记载来源指针 = `.specify/specs/123-commission-fidelity/requirements.md` + `shared/definitions/commission-fidelity-definitions.md`；列出的模板更新项在**同一变更**落地。
3. **宪法模板与 MUST-include 清单同步**（disclaimed）。
   premises：`templates/constitution-template.md` 当前 23 条（末条 XXIII）；`skills/internal/manage-constitution/SKILL.md` 的 MUST-include 条目当前 16 条；per-surface 编号差异是常态（`contracts/governance-landing.contract.md#C-25`）。
   期望：模板新增一条 `Commission Fidelity` 原则；技能 MUST-include 清单新增一条按指针引用的条目；两项与 live 宪法同批。
4. **守卫计数钉同批更新**（disclaimed）。
   premises：`tests/contract/test_constitution_double_landing.py` 的 `TEMPLATE_COUNT=23` / `LIVE_COUNT=24` / `COMMAND_COUNT=16` / watchlist 11 条；`tests/contract/test_fast_fail_discipline.py:1117` 钉 live 版本 `1.21.0`。
   期望：计数钉与版本钉按新读数同批更新；落位运行后两条守卫保持绿。
5. **不回写 confirmed**（disclaimed）。
   premises：owner 文档按名称引用原则、不引用编号（C-28 第 3 项）。
   期望：落位运行 MUST NOT 修改 owner 文档与 `.specify/specs/123-commission-fidelity/requirements.md`（二者作为来源记录保留）。

## S-3 — 落位后核验（disclaimed：落位尚未发生）

以下命令在落位运行完成后由该运行（或其后 review）执行；本线不执行。逐例列前提：

1. **原则唯一落位**（disclaimed）。
   premises：落位运行已提交；最终编号由该运行裁决。
   ```bash
   grep -n 'Commission Fidelity' .specify/constitution.md
   ```
   期望：恰一行原则标题命中（编号可以是任意合法数字形式；本命令不假设 `XXV`）。

2. **镜像无新增漂移**（disclaimed）。
   premises：落位运行不触及 `shared/`（S-2 第 5 条）。
   ```bash
   python3 scripts/python/sync-mirrors.py --check --only shared
   ```
   期望：与落位前基线相比无新增漂移（rc 0；基线读数见 S-1 第 4 条）。

3. **定向契约测试仍绿**（disclaimed）。
   premises：owner 文档已落盘；测试模块已实现；运行时环境具备 pytest。
   ```bash
   SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_commission_fidelity.py
   ```
   期望：全绿且相对冻结基线零新增失败名（SC-009 判据；全绿本身不是判据）。

4. **登记状态推进**（disclaimed）。
   premises：落位运行的 Feature Integration 流程。
   期望：Feature 123 的 registry 读数推进到落位后的合理状态（该推进归落位运行的流程，不归本文件）。

## 失败与边界

- S-1 第 2 条的 `exit=0` 前提不成立（owner 文档缺失）→ 落位 MUST NOT 开始；回到本线 implement。
- 落位运行想修改 owner 文档或本规格 → 违反 C-28 第 3 项，MUST 停止并持出差异说明。
- 本文件不含任何本线待办：S-2 / S-3 的动作全部归线后运行；本线只负责把入参与期望写清。
