# Repair 7 — Resolutions and Adjudication Notes (dated 2026-12-03)

**Stage**: repair7（裁定 #3 后的 analyze 修复回环 7；阶段链 analyze → implement）
**Inputs**: `test-evidence/analyze7-report.md`（0C / 2H：E-01 / B-01）；状态脊 `## USER ADJUDICATION #3 — 2026-12-03T12:22Z`；brief `brief-repair7.md`
**性质**: defect corrections consistent with the approved intent; no scope change, no SC/FR weakening, no new mechanism.

## Dated adjudication note — B-01 (ii)（计量单位收窄）

- 用户裁定（verbatim reading, 2026-12-03T12:22Z）：**the counting unit does NOT include the bilingual concept line `Pinning（钉住）`** — it counts only the anchored key cells of the three closed-set tables（layer tokens / pin forms / anti-pattern ids）。
- 理由（裁定原文）：概念行是 owner 页的**双语命名声明**——属 FR-018 定义 vs 提及边界中的**提及面**，不是定义；把它计入会在词汇表行与常驻节上产生误报（false-positive）。
- 处置：C-08 本体的计量单位删除概念行项并显式声明排除；同一批把「三闭集表、概念行不计」同步到 C-08 的守卫义务、`guards.contract.md` C-39、`data-model.md` V-17、`research.md` R-09 / R-10、`plan.md` PA6、`tasks.md` Notes 的测量陷阱行。`plan.md` Summary 只以指针提及计数单位（A-10 / C-08），不含组成陈述 → 核对无漂移，不改写。
- 关联裁定注记（analyze7 校验者注记 CHK025/U-01 后半）：全角概念行 `Pinning（钉住）` 在表外的出现**一律不计数、也不设扫描**——正是本裁定 (ii) 的直接推论；该半项随本裁定关闭。

## E-01 — T012/T019 选择器精确化（append-only 修法记录）

- 缺陷：T012 的 owner-core 选择 `-k "not guidance and not pattern"` 以 **子串**匹配误排除 C-06 唯一测试 `test_anti_pattern_closed_list`（其名含 `pattern` 子串）→ C-06 修复文本在其绿点无人检验；同时 T019 的 `-k "pattern"` 会顺带选中该测试但无 C-06 归属（选择器分区冲撞）。
- 修法（单读法、局部、可逆）：T012 → `-k "(not guidance and not pattern) or anti_pattern"`（精确测试名载入项）；T019 → `-k "pattern and not anti_pattern"`（与 T012 分区互斥）。pytest `-k` 文法（`_pytest.mark.expression`：`not_expr: 'not' not_expr | '(' expr ')' | ident`）支持该表达式；两个选择器在计划测试名集合上的落点已核对（29 个 owner-page 函数名中仅三个含 `pattern` 子串：`test_anti_pattern_closed_list` 归 T012、`test_pattern_set_five_patterns` 与 `test_pattern_no_closed_set_inline` 归 T019）。
- 证据：`repair7-fix-verification.txt` 的 T012/T019 读数；分区冲撞注记随 T019 行内注记一并修复。

## Repair7 closure map（对应 analyze7 findings）

| ID | 处置 | 落点 |
|---|---|---|
| E-01 (HIGH) | fixed — T012 选择器精确化（`(not guidance and not pattern) or anti_pattern`）使 C-06 唯一测试被其绿点覆盖；T019 选择器收窄（`pattern and not anti_pattern`）消除分区冲撞 | `tasks.md` T012 / T019 |
| B-01 (HIGH) | fixed（按裁定 (ii)）— 计量单位删除双语概念行项、只数三个闭集表的锚定键单元；同批同步守卫义务 / C-39 / V-17 / R-09 / R-10 / PA6 / tasks Notes | `contracts/owner-page.contract.md` C-08 + 守卫义务; `contracts/guards.contract.md` C-39; `data-model.md` V-17; `research.md` R-09 / R-10; `plan.md` PA6; `tasks.md` Notes（`test-evidence/repair7-resolutions.md` 本条 dated 说明） |
| C-01 (M) | fixed — STR-003 Consumed-by 补 FR-020（FR-020 行实引 [[STR-003]]） | `requirements.md` Shared Strings 表 STR-003 行 |
| C-02 (M) | fixed — T007 补 per-check 逆样本声明（10 腿逐项，对齐 C-38；T006 / T008 同形短语） | `tasks.md` T007 |
| F-01 (M) | fixed — 注册面措辞更正：F-01 属编辑修复（repair6 的 tasks T010 / T014 同批同步），非纯裁定关闭；旧 repair6 收据不改写（append-only correction） | `.specify/features.md` 行 120；`.specify/features/120-pinning-methodology.md` Latest Review + Status Tracking |
| E-02 (L) | fixed — SC-004 Source 点名 `test_pinning_distribution.py::test_framework_map_rows` 腿 | `requirements.md` SC-004 Source 行 |
| F-02 (L) | fixed — 测量前提改可复现表述：29 / 10 按可追溯表归属去重；fresh-init 的 2 明确为「C-34 两腿」指针而非 grep 派生，并列出 grep 陷阱形命中 | `tasks.md` Measured Premises「计划测试函数」行 |
| G-01 (L) | annotated, not rewritten — `features.md` 行 120 的 repair2 dated 记录保留同类 `scripts//skills//src` 字面；dated 记录不被回溯改写（non-disposable），detail 文件的 repair2 记录同理 | 本文件本条注记 |

## Scope discipline

- 未删除或弱化任何 SC / FR；未新增机制；plan-owned 改动全部为 minor（逐条 PLAN-EDIT 见 `repair7-plan-declarations.txt`，并以 `audit-plan-changes` 复核）。
- 既有脏文件 `.specify/trigger/index.json` 不提交、不还原。
- 无 push。