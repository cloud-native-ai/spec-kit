# Contract: 审计入口与读数形态（audit-entry）

**Feature**: 132-pinning-audit → Feature 132 Pinning Audit（钉住审计）
**FR 覆盖**: FR-002, FR-003, FR-004, FR-006, FR-009, FR-010, FR-011, FR-012, FR-014
**载体**: `scripts/python/pin-audit.py`（[[STR-001]]，框架源；镜像 `.specify/scripts/python/pin-audit.py` 经 `scripts/python/sync-mirrors.py` strict 对生成）；事实 [[STR-004]]…[[STR-007]]；实体见 `data-model.md` E-4 / E-6 / E-7 / E-8。

本契约规定单一审计入口的 CLI 与接口纪律、扫描面解析、finding 语义与锚点、输出形态、确定性、四态退出码、只读离线与诚实边界。它不规定声明键约束与强调组判据（归 `declaration-and-emphasis.contract.md`），不规定 owner 页语义（归 `owner-and-sensors.contract.md`）。

## 条款

- **C-10** (one entry, one invocation shape): 审计 MUST 恰有一个入口 `scripts/python/pin-audit.py`（[[STR-001]]），无子动作；选项集合封闭为 `--workspace-root PATH`、`--json`、`-h` / `--help`、`--version`。`--workspace-root` 缺省 MUST 经既有 `scripts/python/declaration_reader.py` 的 `find_repo(<引擎文件路径>)` 解析宿主仓库根：返回值名为 `.specify`（镜像形态）时 MUST 取其 parent 为宿主仓库根；显式 `--workspace-root PATH` 覆盖缺省且 MUST 是已存在目录（否则退出 2）；`--workspace-root=` 形式合法（argparse 视作空值并落回缺省根）。四份声明事实 MUST 始终经 `declaration_reader.py` 从引擎所在仓库加载，绝不从被扫描工作区加载。`--help` / `--version` MUST NOT 执行扫描。(FR-003)

- **C-11** (script interface contract): 引擎 MUST 满足 `shared/definitions/script-interface-definitions.md`：`-h` / `--help` 零副作用应答、`--version` 单行身份（经既有 `scripts/python/script_interface_cli.py` helper 运行时读框架版本）、任何未声明选项（含裸 `--` 之后的未声明 token）MUST 在读取任何输入前被拒绝并以退出 2 结束；引擎在 `scripts/python/script-interface-check.py` 下 MUST 零新增违规。引擎 MUST 在任何 sibling import 之前设置 `sys.dont_write_bytecode = True`。(FR-003, FR-010)

- **C-12** (scan surface is declared, never implied): 扫描根与族 MUST 仅从 [[STR-004]] 的 `statement` 解析，引擎 MUST NOT 持有根列表。按规则 [[STR-003]]（`source-shadows-runtime`）：当某族的 framework-source 根（`skills` / `templates` / `shared`）存在时选源根并遮蔽其 runtime 对应根（`.specify/skills` / `.specify/templates` / `.specify/shared`），否则取存在的 runtime 根；仅当没有任何 framework-source 族目录存在时，才把 instruction 面（`.specify/instructions.md`）纳入扫描。扫描对象为选中根下全部 `*.md` 载体（递归、按路径排序）；排除项（机器再生成镜像副本、测试载体与夹具、spec 目录 dated 记录）由扫描面构造排除。读数 MUST 打印实际扫描的族与根（`families` / `scanned`）。事实的 `rule` 非 [[STR-003]]、`families` 为空、族行缺 `name` / `source` / `runtime`、缺 `instruction_surface` 或 `non_observable` 非恰 5 条 MUST 退出 2。(FR-004, FR-012)

- **C-13** (finding semantics and anchoring): 10 个标签各自的触发条件与锚点 MUST 与 `data-model.md` E-6 一致（每个标签恰一组条件，不重叠、不遗漏）：`invalid-declaration`（语法/字段矩阵违规，或站点 locator 解析成功但邻接性不符，一块一条，消息列全部违规；不含主 `site` 越出 `sites`，该情形归 `emphasis-incomplete`）、`dangling-pointer`（owner 不可解析）、`emphasis-incomplete`（列出站点无声明 / 第二条 emphasis / 主 site 越出 sites）、`emphasis-drift`（列出站点身份或逐字 theme 不同）、`undeclared-duplicate`（组内未列成员；无 emphasis 组每个成员）、`second-owner`（同逐字 theme 文本组 ≥2 权威值，每组一条）、`stale-pin`（site 不可解析，含目标文件不存在、标题 0 次或 >1 次；站点 locator 解析先行于邻接性判定，解析失败只记本标签、不再适用邻接性）、`double-inline-conflict`（同站点 ≥2 条 inline pin 且非 priority 全异）、`budget-exceeded`（超预算无 exception，每载体一条）、`unreadable-carrier`（扫描面文件或 locator 目标文件不可读（OSError / UnicodeDecodeError），不得当作解析失败；每不可读路径一条，按解析后的绝对路径去重，line 1，identity `—`；不可读目标同时进入 `unreadable` 清单并跳过该声明后续判定）。每个发出的标签 MUST 属于 [[STR-007]] 事实成员；declaration 级 finding 锚在报告声明（`path` / `line` / site 作 `identity`）。(FR-006, FR-009, FR-011)

- **C-14** (reading shape and stable fields): `--json` 载荷 MUST 含顶层键 `workspace_root`（仓库相对；扫描根与宿主仓库根重合时为 `.`）、`families`（已扫描族名，按事实声明序）、`scanned`（实际扫描根，仓库相对）、`declarations`（每项 `path` / `line` / `site` / `kind` / `form`）、`findings`（`label` / `path` / `line` / `message` / `identity`）、`budget`（`path` / `kind` / `reading`）、`exceptions`（`identity` / `reason`）、`unreadable`（`path` / `reason`）、`not_observable`（5 条）、`exit_scope`（`clean` / `findings` / `unreadable-carrier`）。文本形态 MUST 含 scope、declarations、findings、budget、exceptions、unreadable、`not observable` 清单与缺席陈述；文本与 `--json` 的 finding 集 MUST 一致。读数 MUST NOT 含 score、ranking、覆盖百分比或 followed/violated 结论。(FR-009, FR-014)

- **C-15** (determinism): 声明按 `(path, line)`、findings 按 `(path, line, label)`、exceptions 按 `(path, line)`、budget 按 `path`、unreadable 按路径排序；路径为仓库相对；输出 MUST NOT 含时间戳、绝对路径或环境值。同一工作树两次运行 MUST 在文本与 JSON 两形态均逐字节相同。(FR-009)

- **C-16** (exit codes, closed over four states): 退出码封闭为四态：0 — 干净（exceptions 仍可呈现）；1 — 至少一条 finding；2 — 用法或输入错误（未声明选项含 `--` 之后、缺失 / 非法 `--workspace-root`、声明事实缺失 / 损坏 / 结构不合 / 失配）；3 — 至少一个 `unreadable-carrier` 触发（载体或目标不可读；findings 仍完整打印；存在 findings 绝不遮蔽该状态，3 优先于 1）。退出 2 时 MUST NOT 输出读数；退出 3 时 MUST NOT 报告为零 finding 或 clean。(FR-006, FR-009)

- **C-17** (read-only, offline, no index): 审计 MUST 零写盘（含禁用字节码缓存；无缓存、索引、锁或临时文件）、零网络连接、无持久索引；唯一允许的子进程是预算委派：每个携带 inline pin 的 `skills` 族载体恰调用一次既有 `skill-shape.py <carrier> --json`（C-09；总调用次数 = 该等载体数，无其他子进程）。运行前后仓库树哈希 MUST 一致；审计只读扫描面文件、声明事实与预算 owner 输出。(FR-003)

- **C-18** (honesty and non-observable surfaces): 读数 MUST 恒携带 [[STR-004]] 事实声明的 5 条 `non_observable`；文本输出与 owner 页 MUST 出现陈述「声明缺席既非遵从也非缺陷；本审计只观测交付面」（英文等价句同步在场于文本输出）。不可读载体 MUST NOT 被报告为零 finding；审计 MUST NOT 断言或暗示规则被遵守或被违反；声明缺席既非遵从也非缺陷。文本形态的缺席陈述固定为：`absence: the absence of pin declarations is neither compliance nor a defect; this audit observes the delivery surface only.（声明缺席既非遵从也非缺陷；本审计只观测交付面）`。(FR-009, FR-014)

- **C-19** (advisory stance): 没有任何 pin 声明的工作区 MUST 输出 `declarations: 0` / `findings: 0` 并退出 0；审计只在被显式运行时读取本地文件，MUST NOT 有调度器、后台扫描或自动触发；findings 与 exceptions 只披露，MUST NOT 自动修复、自动 unpin 或作为阻断门。(FR-002, FR-014)

- **C-20** (startup validation of the four facts): 审计启动时 MUST 校验四份事实：closed-set 事实的 `statement` 为列表且成员集等于引擎可发出条件表（[[STR-005]] 2 值 / [[STR-006]] 2 值 / [[STR-007]] 10 值）；[[STR-004]] 的 `statement` 为 mapping 且含 `rule` / `families` / `instruction_surface` / `exclusions` / `non_observable` 键，`rule` 为 [[STR-003]]，`families` 非空且每项带 `name` / `source` / `runtime`，`exclusions` 至少 3 条，`non_observable` 恰 5 条。任何缺失、不可解析、结构不合或失配 MUST 以退出 2 结束且不输出读数。(FR-004, FR-011, FR-012)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-10 / C-11 | FR-003, FR-010 | CLI 探针：help/version/未声明选项/缺省根/显式根；`script-interface-check.py` 零新增违规 |
| C-12 / C-20 | FR-004, FR-011, FR-012 | 源 / runtime 两形态 fixture 的 roots 与 scanned 读数；缺 / 坏 / 失配事实退出 2 |
| C-13 / C-14 / C-15 / C-16 | FR-006, FR-009, FR-011 | 标签矩阵 / JSON 键 / 排序 / 双跑一致 / 四态退出码 fixture |
| C-17 / C-18 / C-19 | FR-003, FR-002, FR-014 | 树哈希不变 / socket-blocked 探针 / 缺席陈述与 5 条不可观测面断言 |
