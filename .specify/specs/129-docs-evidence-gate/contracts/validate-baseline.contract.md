# Contract: docs-utils validate 豁免清单 / 基线（validate-baseline）

**Feature**: 129-docs-evidence-gate → Feature 129 Docs Evidence Gate（文档证据门禁）
**FR 覆盖**: FR-008, FR-009, FR-010, FR-011, FR-014, FR-015, FR-018, FR-019
**载体**: `skills/external/create-docs/scripts/docs-utils.py`（镜像 `.specify/skills/create-docs/scripts/docs-utils.py`）；随技能分发引用文档 `skills/external/create-docs/references/engine-invocations.md` § Validate；设计来源契约，不是第二 owner（存储形态/旗标/身份/生命周期由引擎及其随技能引用文档成文，`--help` 是旗标词表 owner；本契约仅是设计投影）

本契约固定 `--action validate` 的只读基线/豁免机制与其显式更新入口 `--action update-baseline` 的存储形态、身份匹配、
输出、退出码与生命周期。所有输出与退出码 MUST 由程序给出，MUST NOT 由模型判断。
本契约中出现的 `--baseline` / `--note` / `update-baseline` 调用形态在 plan 阶段尚未实现（前提：由 implement 阶段加入引擎与 `--help`），其可执行性由 C-25(d)/(f) 守卫用例钉住；本阶段已执行的命令仅限缺省 `validate`（见 `quickstart.md` S-2）。

## 条款

- **C-09** (baseline store schema): 豁免/基线存储 MUST 为仓库内单一、确定性、机器可读的 JSON 声明文件，缺省路径 `<root>/docs/.speckit/validate-baseline.json`。顶层 MUST 是 JSON 对象且恰含键 `entries`（数组）；`entries` 每条 MUST 是 JSON 对象且恰含四键：`kind`、`path`、`detail`（均非空字符串）与 `note`（字符串，可为空串）。缺失、不可读、非法 JSON、顶层缺 `entries` 或多键、条目缺键/多键/类型不符/`kind`/`path`/`detail` 为空串，均 MUST 判为输入错误（C-13）。规范序列化 MUST 为 `json.dumps(..., ensure_ascii=False, indent=2)` 加尾随换行、条目按 C-14 规定的确定性写出顺序排列。存储形态与旗标 MUST 成文于 docs-utils 侧（本引擎 `--help` 与 `references/engine-invocations.md` § Validate，后者为 owner 成文面并允许新增/更新 schema 与旗标小节）；`shared/workflow/expression-gates.md` MUST 只按路径指针引用该形态，不复述字段/格式。(FR-009, FR-014; SC-004, SC-007)
- **C-10** (validate baseline flag is opt-in and read-only): `--action validate` MUST 接受可选 `--baseline <FILE>`。未提供 `--baseline` 时，`validate` MUST 保持既有缺省行为逐字不变：输出 `{"violations": [...]}`，非空退出 1、为空退出 0，且 MUST NOT 自动加载或探测任何基线文件。提供 `--baseline <FILE>` 时，`validate` MUST 保持只读——MUST NOT 写基线文件、MUST NOT 创建目录、MUST NOT 暂存或提交；`--baseline` 的路径解析以调用方当前工作目录为基准。(FR-008, FR-010, FR-011; SC-004)
- **C-11** (exact identity multiset matching): 违规与基线条目的匹配 MUST 使用精确身份键 `(kind, path, detail)` 三元组，按多重集一对一吸收：同名身份的匹配数 = `min(违规数, 基线条目数)`；无归一化、无前缀/模糊/行号无关匹配；同一身份在违规中超出基线条目数的部分计为新增；身份任一分量变化（如 `detail` 行号或目标文本变化）的违规 MUST 视为新增，不被旧条目吞掉。基线条目中未被匹配的部分 MUST 作为陈旧/已解决条目报告。`--allow-special` 只按其既有语义扩展保留名可接受集，扩展后的违规集 MUST 走同一分类流程。(FR-009; SC-004)
- **C-12** (validate output with baseline): 提供 `--baseline` 时，输出 JSON MUST 保留既有的 `violations` 全量列表（元素键 `kind` / `path` / `detail` 不变、顺序不变）并增量添加 `baseline` 对象，键与集合固定为：`path`（基线文件显示路径：位于 `--root` 内时为相对 `--root` 的 POSIX 路径，否则为解析后绝对 POSIX 路径）、`known`（被基线匹配吸收的违规元素，保持 `violations` 顺序，元素形如 `{"kind","path","detail"}`）、`new`（未匹配的新增违规，保持 `violations` 顺序，同上元素形）、`stale`（未匹配的基线条目，保持基线文件内顺序，元素含四字段 `kind`/`path`/`detail`/`note`）、`counts`（整数计数字典，键为 `violations` / `known` / `new` / `stale`）。豁免/已知条目与陈旧条目 MUST 在输出中可见，MUST NOT 静默省略（豁免不是通过、也不是消失）。(FR-010, FR-011; SC-004)
- **C-13** (validate exit codes and baseline input errors): 未提供 `--baseline` 时退出码语义不变（违规非空 1 / 空 0）。提供 `--baseline` 时，退出码 MUST 为：`new` 非空 → 1；`new` 为空 → 0（`known` 与 `stale` 可见但不阻断）。基线文件缺失、不可读、非法 JSON、schema 或条目畸形 MUST 为输入错误：向 stderr 输出以 `docs-utils: input error:` 起头的错误、退出 2、stdout 不输出成功 JSON；MUST NOT 静默当作空基线通过。(FR-009, FR-011; SC-004)
- **C-14** (explicit update / freeze entry): `--action update-baseline --root <R> [--baseline <FILE>] [--note <TEXT>] [--allow-special <NAME>…]` MUST 是唯一创建或更新基线的入口（validate 自身绝不写入）。缺省基线路径 = `<root>/docs/.speckit/validate-baseline.json`。`--root` 必须为已存在目录（否则输入错误退出 2）；若已有基线文件存在，MUST 按 C-09 严格校验（畸形 → 输入错误退出 2，不覆盖）。更新 MUST 计算当前违规集（与 validate 同一引擎逻辑、含 `--allow-special`），按身份吸收既有条目：留存（`retained`）条目的 `note` MUST 原样保留；被吸收但不再存在对应违规的既有条目 MUST 列入 `removed`（不静默丢失）；新增或超额的条目列入 `added`，其 `note` 取 `--note` 值（未提供时为空串）。输出 JSON 顶层 MUST 含 `path`（同 C-12 显示规则）、`added`、`removed`、`retained` 四个键，元素均含 `kind`/`path`/`detail`/`note`；写出规范 JSON 文件（自动创建父目录）并退出 0。写出条目的确定性顺序 MUST 为：按当前 `violations` 中身份首次出现的顺序分组，同一身份先排留存旧条目（保持旧文件内顺序）再排新增条目；无对应违规的旧条目只进 `removed`、不写出。重复运行于未变工作树 MUST 幂等：`added` 与 `removed` 为空、`retained` 为全部条目、文件字节一致。(FR-010; SC-004)
- **C-15** (CLI contract and flag scope): docs-utils MUST 继续满足 Script Interface Contract：`-h` / `--help` 零副作用并列出全部选项（`--baseline`、`--note` 加入声明选项词表与帮助体）、`--version` 单行身份、未声明选项（含裸 `--` 之后的未声明选项）非零退出。`--action` 取值集合 MUST 增加 `update-baseline` 并保留既有全部动作。`--baseline` ONLY 被 `validate` 与 `update-baseline` 消费（其他动作传入 → 输入错误退出 2）；`--note` ONLY 被 `update-baseline` 消费（其他动作传入 → 输入错误退出 2）。脚本尾部 `# script-interface:86` 块的 `_SIG_DECLARED` 与 `_SIG_HELP` MUST 与真实选项词表一致（`--baseline`、`--note` 入表）。(FR-011, FR-018; SC-006)
- **C-16** (default compatibility and boundaries): 缺省 validate 行为、其它既有动作（`scan` / `expire` / `clean` / `archive-check` / `stats` / `fix-links` / `audit` / `obligation`）的行为与输出 MUST 保持不变；`validate` MUST NOT 自动写盘或自动冻结基线；docs-utils 基线 MUST 与 `doc-consistency-check.py --action structure` 的 `structure-baseline.txt` 互不合并、互不替代；本线 MUST NOT 新增第二分类数据文件、服务或命令。(FR-011, FR-015, FR-019; SC-006, SC-010)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-09 | FR-009, FR-014 | schema 严格校验（缺键/多键/`kind`/`path`/`detail` 空串/类型；`note` 允许空串）→ exit 2；`engine-invocations.md` § Validate 为 owner 成文面，`expression-gates.md` 只按路径引用 |
| C-10 / C-11 / C-12 | FR-008, FR-009, FR-010, FR-011 | 已知/新增/陈旧分类、全量 violations 保留、只读、缺省不加载 |
| C-13 | FR-009, FR-011 | 缺省退出语义不变；带基线 `new` 空 0 / 非空 1；畸形输入 exit 2 |
| C-14 | FR-010 | added/removed/retained 生命周期；note 保留；幂等；显式更新入口 |
| C-15 / C-16 | FR-011, FR-015, FR-018, FR-019 | 新旗标/动作进 `--help` 与词表；`--` 后未声明选项拒绝；既有动作与默认行为不变 |
