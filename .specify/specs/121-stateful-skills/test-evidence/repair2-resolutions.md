# Repair 2 Resolutions — 121-stateful-skills（裁定 #1 后的 analyze 修复回环 2）· 2026-12-04

**Input**: `.specify/specs/121-stateful-skills/test-evidence/analyze2-report.md`（Round 2：1C / 3H / 9M / 8L；F-16 carried；F-01 rejected）
**Brief**: `.specify/.tmp/sdd-loop/tmp/121-stateful-skills/brief-repair2.md`
**Adjudication**: 状态脊 `## USER ADJUDICATION #1 — 2026-12-04T07:33Z`——**D-01 = standalone 块为测试钉住的字面量（合法重复 #2）**；**D-02 = owner 页为通知字面量的唯一值权威**
**Plan constraint**: active（plan_commit = `318f92bb3`；approved_baseline = `b93f9f3de`）；本阶段全部 plan-owned 触碰均为依裁定的缺陷纠正（minor）。

## 1. Closed — CRITICAL / HIGH（4/4）

| ID | Finding | Fix | Files |
|----|---------|-----|-------|
| D-01 | plan 把 standalone 运行期块声明为「机器校验副本」，位于 SSOT 三类合法重复之外且无再生成命令；plan XIV 仍记 ✅ Pass | 按裁定改归类为**测试钉住的字面量（合法重复 #2）**：C-002(b) / C-045 改写为「守卫把 [[STR-002]] + 触发谓词/禁令钉在有状态技能块上，owner 页块模板为比对源，owner 变更即守卫红」；plan XIV 行证据同步；INV-N3 注记；日期化审计段追加修订说明（保留记录，不改写历史）；不新增生成器/机制 | `contracts/owner-page.contract.md` C-002、`contracts/notice-carrier.contract.md` C-045、`plan.md` XIV + 审计段、`data-model.md` INV-N3、`tasks.md` Notes |
| D-02 | 通知字面量所有权分裂：FR-001(f) 称 owner 页拥有，C-040 又称 requirements STR 表为「值权威」 | 按裁定：**值权威 = owner 页提示节**（C-040 改写，携带一次）；requirements `STR-002` 行 = **规格引用锚点**（citation only）；C-089 澄清守卫解析本表为 guard copy；requirements Shared Strings 的 Citation convention 只补一句引用归属（FR 语义不变，FR-001(f) 已与裁定一致） | `contracts/notice-carrier.contract.md` C-040、`contracts/distribution-guards.contract.md` C-089、`requirements.md` § Shared Strings、`plan.md` XIV、`data-model.md` INV-N3、`tasks.md` C-040 行 + T007 |
| F-18 | SC-005/T002 冻结的 `--summary` 只输出聚合计数 → 比较单元对 scan-confirmation-gates 为空集，零新增腿真空绿；命令根不一致（`scripts/` vs `.specify/scripts/`） | 命令改 `--root . --json`，比较单元 = JSON `gates` 数组逐条 finding（以 `id` 识别、全字段比较）；三扫描器命令根统一为 `.specify/scripts/python/`；SC-005 逐扫描器点名比较单元（`gates` 数组 / `finding: ` 行 / 违规发现行），T002 冻结同口径，T031 按同口径复跑比较 | `requirements.md` SC-005 + Source、`tasks.md` T002/T031 |
| E-04 | Step 3 已入 C-026/FR-009(1)/T015，但 T006 守卫断言清单与 CS-1/E-6/plan:108 仍只列 Step 2/6/8 → 删 Step 3 句子守卫不红 | T006 断言清单改为 create-skills Step 2/3/6/8；C-060 CS-1 行补 Step 3；E-6 CS-1 义务补 standalone 提示块；plan 项目结构行改 Step 2/3/6/8（删 Step 3 句子时 C-026/C-060 转红） | `tasks.md` T006、`contracts/consumer-surfaces.contract.md` C-060、`data-model.md` E-6、`plan.md` 项目结构 |

## 2. Closed — MEDIUM / LOW（单读法机械修复，15 项）

| ID | Severity | Fix | Files |
|----|----------|-----|-------|
| F-16 | MEDIUM | SC-002 正向腿改由 `tests/fixtures/stateful-skills/` 夹具对承载（`stateful-skill` 成对成立、`stateless-skill` 缺省不携带；夹具在扫描单元之外）；SC-002 Source/T006/T020 同批点名夹具对——双树 122 个 `SKILL.md` 全缺省的真空不再吞掉正向断言 | `requirements.md` SC-002(+Source)、`tasks.md` T006/T020 |
| E-05 | MEDIUM | SC-003 改三载体形态框架（standalone 块 / 项目编译行 / 模板 Feedback 指针，C-053 纳入；(a5) 形态互斥）；Source 同步；quickstart S-9 补模板 Feedback 指针链；data-model CS-8 与 Validation Rules 同步三形态；tasks US3 IT/T025 措辞同批 | `requirements.md` SC-003(+Source)、`quickstart.md` S-9、`data-model.md` E-6/Validation Rules、`tasks.md` US3 IT/T025 |
| C-02 | MEDIUM | C-092 容器审计：基线 = implement 入口的 `git rev-parse HEAD`（T002 冻结 `container-baseline-<entry-sha>.txt`；`311e9778e` 明确标注为 Phase 0 研究基线，非容器审计基线）；实现后树钉为 T031 时刻 HEAD 树（工作树另有未提交变更以 `git status --porcelain` 逐条披露后并入）；分类谓词 owner = FR-012 定义 + 守卫实现（原先「实现阶段容器审计契约」为不存在工件）；SC-005/Source、T002/T008/T031、quickstart S-7、research R-11、feature-ref、tasks Notes 同批对齐 | 见 PLAN-EDIT 清单 |
| F-19 | MEDIUM | C-084 改为「与源按 init 的 `rewrite_paths` 投影后逐字节一致（投影恒等时即逐字节一致）」；T009/T030、quickstart S-8 同措辞——与 `copy_local_templates` 的投影事实一致 | `contracts/distribution-guards.contract.md` C-084、`tasks.md` T009/T030、`quickstart.md` S-8 |
| F-20 | MEDIUM | Requirement Coverage Map 反向投影修正：FR-001 删去无据的 T031；FR-009 补 T018（CS-5 模板/脚手架面）；SC-005 补 T008（容器审计谓词在守卫落定） | `tasks.md` 覆盖图 |
| F-21 | MEDIUM | C-047 第四格（`manage-anchor` 两者皆无形态）补任务行断言：T025 增现状腿（无最终小节且无 stateful → 无义务；种入 `stateful: true` → 红、复原 → 绿）；C-066 只读义务补 T031 断言（运行前后制品哈希零改动 + 唯一入口 T035 冒烟） | `tasks.md` T025/T031 |
| A-04 | MEDIUM | plan Summary 对 FR-012 九成员封闭集的复述改为指针（成员集以 FR-012 为唯一枚举） | `plan.md` Summary |
| E-06 | LOW | fresh-init 清单腿补 improve 清单：C-084 / T009 / T030 / quickstart S-8 增 `.specify/skills/improve-skills/references/skill-quality-checklist.md` 状态性检查项指针腿 | `contracts/distribution-guards.contract.md`、`tasks.md`、`quickstart.md` |
| B-01 | LOW | SC-004(e) 例外可判定化：形状门 exit 0；例外仅当五字段具名记录（`path`/`exit_code`/`owner`/`reason`/`reopen_condition`）落 `test-evidence/shape-gate.txt`，缺记录的失败即本项不成立 | `requirements.md` SC-004 |
| A-06 | LOW | plan XI 证据措辞收窄：框架面编辑落框架源（`shared/`、`skills/`、`templates/`、`tests/`），spec 制品与证据落 `.specify/specs/121-stateful-skills/`（规划/证据面）——Two Hats 声明不越界 | `plan.md` XI |
| F-24 | LOW | EP-003 修正为投影感知：六镜像对零漂移，其中 `scripts` 对含 6 个投影文件（`PROJECTED_FILES`，按 `mirror == project(source)` 判定并命名 kind），其余 131 个文件逐字节一致；research B-1 与 tasks 实测行追加口径注记（日期化读数不改写） | `plan.md` EP-003、`research.md` B-1、`tasks.md` 实测行 |
| F-25 | LOW | quickstart S-4 补「有状态缺 standalone 块」逆样本腿并点名夹具对正向腿；S-8 补 improve 清单腿（与 E-06 同源） | `quickstart.md` S-4/S-8 |
| F-26 | LOW | owner-page 契约头补 FR-009；attribute-declaration 契约头补 FR-009（C-026…C-028 的义务均属 FR-009） | `contracts/owner-page.contract.md`、`contracts/attribute-declaration.contract.md` 头部 |
| F-27 | LOW | T027/T028 的 blockedBy 由 T025 改为 T026——US4 在 US3 验证（含演练）完成后才可开始，与「US1→US2→US3→US4」声明顺序一致 | `tasks.md` T027/T028 |
| F-28 | LOW | C-028 merge 义务点名指针目标（指向 [[STR-001]]，不复述判据），使 SC-002 的三面指针断言有对应字面量 | `contracts/attribute-declaration.contract.md` C-028 |

## 3. Kept — 未修条目与 disposition

| ID | 严重度 | Disposition |
|----|--------|-------------|
| A-05 | MEDIUM | 保持原样：FR-006 六项否定清单在 Out of Scope 与 C-010 各有一次规范性出现；指针化方向（哪一侧改为指针）存在两种读法，未列入简报机械可修集 → 交 analyze3 判定（无覆盖后果） |
| F-22 | MEDIUM | 保持原样：013 详情 L123 是日期化绑定记录中的既有措辞；改写日期化记录需裁定「日期化记录豁免 vs 复述违规」的适用边界（F-09 同类邻面的范围延伸），未列入本题机械集 → 交 analyze3 判定 |
| F-01 | HIGH（rejected，不变） | 已驳回，无动作（附录证据边界保留在 Round 1 报告） |
| A-01, A-02, F-10…F-14 | LOW | deferred（不变，沿用 Round 1 disposition） |
| F-17 → F-23 | — | analyze2 已按 Round 2 重述处理（F-23 re-raised 项无新增动作面） |

## 4. PLAN-EDIT declarations（全部 minor）

- PLAN-EDIT: `.specify/specs/121-stateful-skills/contracts/owner-page.contract.md` — F-26 头部补 FR-009；D-01 C-002(b) 复制分类改写；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/contracts/notice-carrier.contract.md` — D-02 C-040 值权威改写；D-01 C-045 复制分类改写；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/contracts/attribute-declaration.contract.md` — F-26 头部补 FR-009；F-28 C-028 点名指针目标；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/contracts/consumer-surfaces.contract.md` — E-04 C-060 CS-1 补 Step 3；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/contracts/distribution-guards.contract.md` — F-19 C-084 投影措辞 + E-06 improve 清单腿；D-02 C-089 guard-copy 澄清；C-02 C-092 基线/after-tree/分类谓词 owner；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/plan.md` — D-01/D-02 XIV 行；A-04 Summary 指针化；A-06 XI 证据收窄；E-04 项目结构行；F-24 EP-003；日期化审计段追加裁定修订说明；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/data-model.md` — D-01/D-02 INV-N3；E-04 E-6 CS-1；E-05 CS-8 + Validation Rules；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/quickstart.md` — F-25 S-4/S-8；C-02 S-7；E-05 S-9；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/research.md` — C-02 R-11 基线标签与 after-tree/谓词 owner；F-24 B-1 口径注记；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/feature-ref.md` — C-02 SC-005 行基线标签；分类=minor

未触碰：`plan` 的 Decision Tensions / Complexity Tracking / Mirror Obligations 表（无对应发现）；无 substantive 变更。

## 5. 自裁决假设（Assumptions，按简报「访谈式自行裁决并记录」）

- **F-18 命令形态**：选 `--json`（逐 gate 记录在 `gates[]`，以 `id` 识别），因为 `--summary` 的聚合输出结构上永不产生逐条行（实读 `scan-confirmation-gates.py:189-197`）；比较单元 = `gates[]` 逐条对象全字段比较。命令根统一为 `.specify/scripts/python/`（与 T002 既有冻结行一致；源与镜像逐字节相同，二者等价，必须择一为规范口径）。
- **C-02 after-tree**：「实现后树 = 容器审计执行时刻（T031）的 HEAD 树；工作树若另有未提交变更，以 `git status --porcelain` 逐条披露后并入差集」——为「实现后树」给出单一可判读法，避免审计时刻歧义。
- **C-02 分类谓词 owner**：定义 owner = FR-012（成员集唯一枚举）；判定程序由 `tests/contract/test_stateful_skill_surfaces.py` 实现（T008 落定）；C-092 拥有比较机制。原「实现阶段容器审计契约」不存在，故不保留该悬空指称。
- **F-24 范围**：修正 EP-003（operational premise）；B-1 为日期化读数，只追加口径注记不改写命令/读数；tasks 实测行同批注记。
- **A-05 / F-22**：保留原因见 §3（两读法/日期记录边界，不属单读法机械集）。

## 6. Deterministic gates（repair2-* 证据）

- `validate-requirements.py` → `status: ok`，0 error / 0 warning（242 行，20 definition rows，3 shared strings）— `repair2-validator.txt`
- `validate-tasks.py` → `PASS`，0 error / 0 warning — `repair2-tasks-validator.txt`
- `pre-analyze-check.py --stage requirements` 与 `--stage tasks` → `decision=pass`，errors=0，advisories=72（全部为计划内待建路径）— `repair2-pre-analyze-requirements.txt` / `repair2-pre-analyze-tasks.txt`
- `account-clause-coverage.py` → 121 作用域不变（FR 13/13；claimed 57）；`uncovered beyond baseline: 3`，三个名字全部属于外部并发线 088（C-56/C-57/C-68）且由 088 工作树未提交的 tasks.md 编辑造成（HEAD 版各认领 1 次、工作树版 0 次）——归因证明见 `repair2-coverage-delta-proof.txt`；088 未触碰 — `repair2-coverage.txt`
- `validate-decision-tensions.py --spec …` → `status: ok`（1 record，channel HIGH-or-0 = 0）— `repair2-tensions.txt`
- `glossary-utils.py --action validate` → `valid: true` — `repair2-glossary.txt`
- `sync-mirrors.py --check` → rc 0（六镜像对零漂移，含 6 投影文件）— `repair2-mirrors.txt`
- 注册表守卫（唯一入口 `scripts/bash/run-tests.sh`，`SPECKIT_PYTHON=/usr/local/bin/python3`）→ 6 passed，rc 0 — `repair2-registry-guards.txt`
- `flow-class-check.py --action lookup --unit-id "spec:121-stateful-skills"` → `flow_class: execution` / `source: declaration` / `marker: null` — `repair2-flow-class.txt`

## 7. Test budget（E3）

`targeted-set-v1`，stage_base=`4ad0974c3`：本阶段变更集全部为 spec 制品与证据（无 `src/`、`scripts/`、`tests/`、`skills/`、`templates/`、`shared/` 可执行面变更）→ 文档型，定向测试集为空，E3 行以 `status=not-run-docs-only` 六项缩减字段记录（`repair2-stage-status.jsonl`）；注册表两个守卫作为行级辅助证据定向运行（6 passed，见 §6）。

## 8. 提交切片

- `4eed35d78` — spec / plan 制品修复（requirements + 5 contracts + plan + data-model + quickstart + research + feature-ref）
- `a432ba270` — tasks 修复
- 本提交 — 证据（repair2-*）、E3 行、本决议记录与状态脊更新

**Wrap-up 引擎读数（去重而非新写）**：`exec-quant --action collect`、`feedback-utils --action record` 与 `run-determination --action determine` 对 `(skill:sdd-loop-driver, r20261204T042000Z-121a)` 均按设计拒绝重复——该 run 的既有记录（exec-quant `20261204T064623613515Z-e176c0d3.json`；feedback `20261204T064632Z-skill-sdd-loop-driver.md`，阈值 739/10 → should_prompt=true，非阻塞、绝不自动上送；run-determination `20261204T064618Z-run-determination-…`）继续作为本 run 的权威记录；determine 在去重分支提前返回，**未 settle 任何既有记录**，故本阶段无 settle 提交。repair2 自身的评审文本以本文件为记录载体（引擎按「One run, one record」不追加第二条）。

## 9. ANOMALY

- ANOMALY: `account-clause-coverage.py` 报 `uncovered beyond baseline: 3`（088-speckit-visualization C-56/C-57/C-68），来源为外部并发线 088 工作树中未提交的 tasks.md 编辑（HEAD 版各认领一次、工作树版零次）；121 作用域不变（claimed 57 / FR 13/13），088 未触碰，归因证明见 `repair2-coverage-delta-proof.txt`。
- ANOMALY: 共享工作树的当前分支名在会话开始后由 `122-user-authentication-system` 变为 `123-user-authentication-system`（外部并发线的分支操作，非本阶段进程）；本阶段提交按既有 121 线做法落在当前分支，未切换/未重置。
- ANOMALY: 探索性只读运行 `script-interface-check.py --root .`（为核对 SC-005 比较单元输出形态而发起，非证据行）被宿主 600s 超时终止，遗留 root 所有的探针沙箱 `.specify/.tmp/script-interface-p8hun454/`（gitignored 临时根内，非制品；agent 无权限删除，清理由 temp-root housekeeping 承接）。
- 未发现其他异常（本阶段无纠正 vs 裁定的就地修平；全部修复按裁定与单读法执行）。