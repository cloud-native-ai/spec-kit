# Plan Stage — Same-Author Audit Record（同作者检测门）

**Date**: 2026-12-04 | **Spec**: 121-stateful-skills | **Baseline**: `311e9778e`
**Gate owner**: `.specify/shared/workflow/objective-analysis-gate.md`

## Condition & split

- **Same-author condition**: 成立。requirements 制品早于本会话；被评分的 `plan.md`、`research.md`、`data-model.md`、`contracts/`、`quickstart.md`、`feature-ref.md` 由本会话同一代理在分钟级时间窗内撰写。
- **Detection split**（互不相交，两个全新上下文的只读子代理）：
  - **Detector-A（宪法合规复核）**：读宪法全文 + 全部 plan 制品；逐条判定 24 条原则；抽查 18 个 file:line 锚点与全部计数。
  - **Detector-B（生成后质量门复核）**：内部思考残留扫描；可执行示例的验证义务核对（与证据文件逐条比对）；plan 完整性；映射表当断言核验；跨制品一致性。
- **Validation**：由编排者（本代理）逐条裁定并修复；检测与裁定分离，无代理验证自己产出的发现。
- **Downgrade rate**: 0 —— Detector-A 5 条 high + 3 条 observation、Detector-B 6 条 high + 4 条 observation；11 条 high 全部确认并修复；7 条 observation 中 6 条确认修复、1 条有据拒绝。自作者集合上 0 降级，按 gate 视为「检测要求偏低或制品确异常干净」的信号——复核后判断为：两份检测均提供了可复核的复测证据（行号/命令/输出），且修复均为实质改写而非措辞让步。

## Detector-A findings & dispositions

| # | 传播面 | 发现 | 裁定 | 修复落点 |
|---|--------|------|------|----------|
| A-F1 | notice 守卫 / tasks | 载体矩阵缺「既无 Wrap-up 也无 Feedback」第四格；`skills/internal/manage-anchor/SKILL.md` 属此类（实测 61 个 SKILL.md / 60 个编译面） | 接受（high） | C-047 第四格 + C-043 接受判据 + R-4/B-5 + quickstart S-2 |
| A-F2 | owner 页 / notice 守卫 | STR-002 权威两处声明冲突（owner 页 vs Shared Strings） | 接受（high） | C-040 重写（值权威 = STR 表，规则载体 = owner 页，修复方向明确） |
| A-F3 | C-002/C-012 / surfaces 守卫 | 「允许复制」指错清单；计量单位 owner 两处自称 | 接受（high） | C-002 改指 SSOT 指南三类 + FR-008 例外；C-012/INV-F1 明确 owner = owner 页、data-model 为投影 |
| A-F4 | owner 页 standalone 块 | standalone 块复制不在 XIV 三类合法重复内且无漂移防护 | 接受（high） | C-045 定义为机器校验副本 + 守卫规范化比对；C-002 (b) 明示例外依据 |
| A-F5 | tasks / quickstart | 计数口径错误（33 命令模板 vs 27 编译面；61 SKILL.md vs 60 编译面） | 接受（high） | plan Technical Context/Source Tree/Mirror Obligations、C-081/C-082、research B-5、quickstart S-2 |
| A-F6 | none | EP-010 裸名证据锚 | 接受（obs） | EP-010 补全路径 |
| A-F7 | none | Complexity Tracking 误称 C-066/C-087 载次序义务 | 接受（obs） | 改为「次序义务由 /speckit.tasks 在 tasks.md 安排」 |
| A-F8 | none | Decision Tensions 节用 `.specify/shared/...` 路径与 A-07 不一致 | **拒绝（有据）** | plan 模板 § Decision Tensions 明确要求该指针取仓库根 `.specify/` 形式（与 `.specify/constitution.md` 同形）；它是读者指针，不是编辑目标 |

## Detector-B findings & dispositions

| # | 传播面 | 发现 | 裁定 | 修复落点 |
|---|--------|------|------|----------|
| B-F1 | plan T-001 / C-052 | B-7（节字节）无命令字面量与执行记录 | 接受（high） | `test-evidence/plan-baseline.txt` 追加 B-7 命令与输出（2264 B） |
| B-F2 | Inherited Blockers | B-10 执行记录缺失 | 接受（high） | 同上追加 B-10 命令与输出（013 无 Deferred；057 五条 pass、deferred_tasks 空） |
| B-F3 | EP-006 / T-001 | B-5/B-6 命令与证据不对应（指纹与行输出未记） | 接受（high） | 同上追加 B-5/B-5b/B-6 原文输出（指纹 2845f5641171、两处散文命中） |
| B-F4 | none | EP-010 `--help` 无输出记录 | 接受（obs） | 同上追加两引擎 `--help` 首行 |
| B-F5 | none | quickstart S-10 未执行且无逐例声明 | 接受（obs） | S-10 改为已执行读数 + 逐例声明；plan § Phase 1 Summary 同步 |
| B-F6 | tasks/verification | FR→条款映射错：C-085 计入 FR-011；C-011 无引用；C-088 重复；.gitignore 义务无条款 | 接受（high） | feature-ref 表重映射；C-083 补 .gitignore/交付面禁令 |
| B-F7 | 注册表 / 状态门 | 「spec 121 Draft → Planned」不可核（无 Planned 载体；013 保持 Implemented） | 接受（high） | features.md 与 013 详情改写为「无独立状态迁移，父状态保持 Implemented」 |
| B-F8 | notice 守卫 / owner 页 | INV-N3 与制品内字面量引用自抵触 | 接受（high） | INV-N3 明确治理对象 = 交付面；plan 制品为规划记录，不属其治理 |
| B-F9 | 容器审计 | C-092 九类再枚举违反 FR-012「MUST NOT 另行枚举」 | 接受（high） | C-092 与 R-11 改为引用 FR-012 成员集，只定义比较机制 |
| B-F10 | owner standalone 块 | 门字面量缺 `:-.` 缺省，与 runtime-mode 规范检测不同形 | 接受（high） | C-045 与 R-5 改用 `${SKILL_WORKDIR:-.}/.specify/` |

## Post-repair gate re-runs

pre-analyze `--stage plan`：decision=pass / errors=0 / advisories=44（全为计划内交付路径）；`validate-decision-tensions`：ok / 1 record / 0 error；`validate-requirements`：ok；structure：not-applicable（execution）；decomposition `--mode plan`：proceed（13 FR）。逐字见 `test-evidence/plan-pre-analyze.txt` 与 `plan-gates.txt`。