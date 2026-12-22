# Path-Time Positioning（文件路径的时空定位）

## Owner Declaration(所有者声明)

本文件是「文件路径的时空定位(Path-Time Positioning)」概念的**单一真源(single source of truth)**：框架源位于 `shared/definitions/path-time-positioning-definitions.md`，运行时镜像位于 `.specify/shared/definitions/path-time-positioning-definitions.md`（由 `scripts/python/sync-mirrors.py` 生成，永不手改）。本文件拥有本概念的全部事实面，每个面的可判定规则只在本文件出现一次：

- 术语、定义与组成约束 — 本页 `Definition and Components(定义与组成)` 节；
- 活路径引用与时间冻结引用的判据与接受形态 — 本页 `Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)` 节；
- 规范形态、可接受变体、封闭转义、路径安全与往返边界 — 本页 `Canonical Form, Variants and Escaping(规范形态、可接受变体与转义)` 节；
- 内容锚点与内容标识语义 — 本页 `Content Anchors and Content Identity(内容锚点与内容标识)` 节；
- 时间、对象与仓库语义 — 本页 `Time, Object and Repository Semantics(时间、对象与仓库语义)` 节；
- 解析与校验语义 — 本页 `Resolution and Validation Semantics(解析与校验语义)` 节；
- 相邻概念边界表 — 本页 `Adjacent Concept Boundaries(相邻概念边界)` 节；
- 框架面采用分类与义务 — 本页 `Framework Surface Adoption Classification(框架面采用分类)` 节；
- 兼容、迁移与非目标 — 本页 `Compatibility, Migration and Non-Goals(兼容、迁移与非目标)` 节；
- 声明事实与引擎指针 — 本页 `Declarations and Engine Pointers(声明事实与引擎指针)` 节。

**机器可读闭集的单一声明**：动作、锚点种类、时间输入类别、结果类别、工作区观察、规范形态 token 与退出码等封闭机器值域由唯一最小声明事实 `shared/declarations/facts/path-time-positioning.yaml` 拥有，并经 `scripts/python/declaration_reader.py` 读取；本页是其语义 owner，以指针抵达该事实，MUST NOT 在别处保留第二份封闭元组或闭集副本。

**指针-only 义务(pointer-only duty)**：任何其他位置（文档、模板、技能、代理指令、脚本注释、守卫）MUST 只按「路径(+ 节锚)」引用本文件或其登记事实，MUST NOT 提供本概念的第二定义点，MUST NOT 复述本页的闭集、表格或判据。既有相邻 owner 的名称、节锚与语义保持原样；对既有面的变更只允许最小 additive 指针句。

## Definition and Components(定义与组成)

**规范双语术语(canonical bilingual term)**：`Path-Time Positioning（文件路径的时空定位）`。可接受别名(aliases)：`spatiotemporal positioning`、`时空定位`、`path-time locator`。词汇表登记在 implement 收尾按既有 glossary 协议以 `origin=auto` / `status=proposed` 落盘（unattended 无用户确认，不使用 `user`/`confirmed`），双语指向本文件，不与 Pinning / Anchor / History / Memory 等既有词条合并同义，不复制本页闭集。

**定义(definition)**：一个时空定位(path-time positioning / path-time locator)把两个组件结合在一起，用以明确指向某一 Git 版本下的一个文件或文件内内容：

- **空间组件(spatial component)**：仓库根相对 POSIX 文件路径(repo-root-relative POSIX path)，可带**至多一个可选的内容锚点(content anchor)** 指向该文件 blob 内的具体位置；路径 MUST 为仓库根相对形态，不含仓库身份，不做大小写折叠或 Unicode 归一化。
- **时间组件(temporal component)**：Git 版本标识(Git version identifier)——可被确定性解析为**恰好一个提交对象 ID(commit object ID)** 的输入；可接受形态封闭为完整提交对象 ID、缩写提交形状与可变 ref（`HEAD`、branch 名、轻量或 annotated tag 名），解析后归一化为完整小写提交对象 ID 并披露输入类别。

**两者缺一不可(both components are required)**：只有空间组件（纯路径）是**活路径引用(live path reference)** 或空间-only(spatial-only) 引用，不是时空定位；只有时间组件（提交或区间，commit/interval-only）是时间-only(temporal-only) 身份或区间引用，也不是时空定位。任一单组件 MUST NOT 被呈现或升级为时空定位。

**明确性(determinism)**：定位的「明确」以对 **Git 对象库(Git object store)** 的确定性解析为准——解析只读取解析提交对象的树与 blob，不以文件系统当前内容、文件修改时间(mtime) 或「最新 HEAD」猜测；同一仓库状态与输入下输出逐字节一致，且不改写任何 Git 状态。

**可选组件**：
- **内容锚点(content anchor)**：可选且每个定位符至多一个，种类封闭为 `line` / `heading` / `symbol`，语义归本页 `Content Anchors and Content Identity(内容锚点与内容标识)` 节。
- **内容标识(content identity)**：**可选且独立(optional and independent)** 的 Git blob 对象 ID，只用于内容一致性校验；它不构成定位，也 MUST NOT 替代空间组件或时间组件中的任何一个；不进入规范文本定位语法，不参与往返比较。

**仓库身份不内嵌(repository identity is not embedded)**：仓库身份(repository identity) MUST NOT 内嵌于定位符；定位符在哪个仓库上下文中解析，由调用或评估时的显式 Git 仓库根上下文决定。

## Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)

本概念把对文件或内容的引用分为两类，并按固定判定顺序给出封闭裁决。

**判据顺序(fixed decision order)**：① 若引用意在指向**当前 owner / 当前定义 / 当前文件位置**，并预期随文件演化继续指向当前内容 → **活路径引用(live path reference)**；② 若引用陈述的是**某一 Git 版本下文件内容或过去状态**（dated 记录、评审、验证、checkpoint、状态脊、seal 回执、历史与会话记录等载体中的内容主张）→ **时间冻结引用(time-frozen reference)**；③ **混合载体(mixed carrier)** 按字段/行(field/line) 分别归类——当前态字段是活路径引用，dated 内容主张是时间冻结引用；④ 没有显式时间上下文而使用「当前 HEAD / 最新版本 / mtime」等措辞的写法 MUST NOT 被接受为时空定位。

**检验问句(test question)**：若目标文件在后续提交发生变化，该陈述是否仍在陈述**旧内容(old content)**？是 → 时间冻结引用；否（应继续指向当前内容）→ 活路径引用。

**活路径引用(live path reference)**：MUST 保持空间-only(spatial-only)，MUST NOT 被要求、自动改写或追溯加上时间组件；既有活引用（owner 指针、docs 链接与 `Source:` pointer、`path#Heading` pinning locator、`path:line`、技能引用等）保持原样。

**时间冻结引用(time-frozen reference)**：MUST 组合空间与时间，且只以两种**接受形态(accepted forms)** 之一表达：

- **(a) 自包含(self-contained)**：使用规范定位符（或等价的结构化字段形态），由定位符自身携带完整空间与时间组件；
- **(b) 上下文绑定(context-bound / record-level)**：同一记录或同一明确限定小节内存在**唯一**显式时间上下文，且该字段为**不可变(immutable)** 完整提交 ID 或其**已归一化(normalized)** 完整提交 ID（如 `REVIEW_BASE` / `REVIEW_HEAD`、`baseline_commit`、`stage_base_commit` / `spine_stage_base_commit`、`pinned_commit` 或 dated 记录显式提交字段）；该范围内的路径按该提交解析。

**多提交(multi-commit) 记录**：单一记录级上下文不足以绑定（如 base/head 双区间、多提交范围或同时出现 base 与 head 字段）时，每个路径引用 MUST 显式绑定到对应提交（自包含规范定位符或逐引用显式提交字段/限定小节）。

**拒绝形态(rejected forms)**：无显式时间上下文而暗示「当前 HEAD」「最新版本」「mtime」的写法 MUST NOT 被接受；**冻结记录 MUST NOT 持久化可变 ref(mutable ref)、缩写提交(abbreviated commit)或非完整提交 ID** 作为时间锚点；内容标识可选且独立，不替代空间或时间组件。

**不回溯重写(no retro rewrite)**：新义务只适用于新建或修改的内容；既有记录（spec、docs、features、history、session、knowledge、evidence、journal 与 dated 记录）MUST NOT 被回溯改写或回填，既有 `base..head` 区间语义与 review/acceptance 归属不变。

## Adjacent Concept Boundaries(相邻概念边界)

下表逐行划清本概念与相邻概念的边界，每行给出「概念 / 是否时空定位 / 可判定判据 / 既有 owner 指针」。本表 MUST NOT 推翻既有 owner 的语义，也 MUST NOT 把既有活引用重定义为时空定位；既有 owner 的语法、字段与语义保持原样，需要时只以指针抵达。

| 概念(concept) | 是否时空定位(is path-time positioning) | 可判定判据(decidable criterion) | 既有 owner 指针(existing owner pointer) |
|---------------|-----------------------------------------|---------------------------------|------------------------------------------|
| 普通文件路径 / Markdown 链接 / docs `Source:` pointer | 否（活路径引用） | 空间-only、无时间组件，指向当前 owner 或当前位置 | `docs/concepts/documentation-model.md` § Source Pointer Grammar；`shared/guidelines/one-source-of-truth.md` |
| `path#Heading` pinning locator | 否（空间-only 活定位符） | 路径 + 标题锚点，无时间组件；pin-audit 只解析声明 | `shared/definitions/pinning-definitions.md` § 定位符；`scripts/python/pin-audit.py` |
| `path:line` | 否（空间-only 活引用） | 路径 + 行号，校验文件存在与行范围，无时间 | `shared/guidelines/checklist-methodology.md` § file-line |
| 技能引用（bare / slash / at / `skill:` / 路径） | 否 | 技能名/路径归一化到技能或命令面，非文件内容定位 | `shared/definitions/skill-reference-definitions.md` |
| 证据指针 / `evidenceRefs` | 否（可作时间敏感载体取值） | 仓库相对路径或不可逆哈希，无时间；需要时间时用本机制组合 | `skills/internal/collect-evidence/references/evidence-contract.md` |
| journal 指针 `persistent:<kind>:<target>[#<anchor>]` / `runtime:<kind>:<target>` 与 `commit:<sha>` | 否（单组件指针文法） | `persistent:commit:<sha>` 只时间、路径指针只空间；并列出现不等于组合定位符；journal 文法不变 | `shared/declarations/facts/journal-format.yaml`；`scripts/python/journal-utils.py` |
| `commit:<sha>` / `base..head` / `REVIEW_BASE` / `REVIEW_HEAD` | 否（时间-only 或区间） | 标识版本或区间，不指向具体路径/内容；区间不接受为时间组件，可作记录级上下文 | `skills/external/sdd-loop-driver/references/stage-prompts.md`；`shared/workflow/acceptance-hardening.md` |
| 依赖版本 pin（`pyproject.toml`） | 否 | 工具/依赖版本约束，非内容定位 | `pyproject.toml` |
| seal `pinned_commit` | 否（时间-only 字段） | 封装回执的提交身份（40 字符小写 hex），可作记录级时间上下文 | `scripts/python/seal-utils.py` |
| 状态脊 `stage_base_commit` / `spine_stage_base_commit` | 否（记录级时间字段） | 阶段基线提交 ID，可作上下文绑定 | `skills/external/sdd-loop-driver/references/state-awareness.md`；`skills/external/sdd-loop-driver/scripts/loop-state.py` |
| Anchor / Goal 定义 | 否（活撰写定义） | `.specify/anchoring/`、`.specify/goals/` 的活档案；引用为活路径 | `shared/definitions/anchor-definitions.md`；`shared/definitions/goal-definitions.md` |
| `git rev-parse` / `git show <rev>:<path>` / `git blame` | 否（既有 git 用法） | 既有查询操作，语义不变；引擎只复用同类只读对象查询 | git 本身；既有脚本如 `scripts/python/doc-consistency-check.py` |
| 内容标识 / 内容摘要（content identity / digest） | 否（独立可选组件） | 只校验内容一致性，无路径/时间定位，不能单独或替代定位 | 本 owner（`Content Anchors and Content Identity(内容锚点与内容标识)` 节） |
