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

## Canonical Form, Variants and Escaping(规范形态、可接受变体与转义)

**规范文本形态(canonical text form)**：`<commit-id>:<path>[#<anchor>]`。其中：

- `<commit-id>` 为完整小写十六进制提交对象 ID(complete lowercase hex commit object ID)，长度随仓库对象格式（`sha1` → 40 位、`sha256` → 64 位）；
- `<path>` 为仓库根相对 POSIX 路径(repo-root-relative POSIX path)；
- `[#<anchor>]` 为可选且至多一个的内容锚点；仓库身份 MUST NOT 内嵌于定位符；**内容标识(content identity) MUST NOT 出现在规范文本语法中**。

**固定分段顺序(fixed segmentation order)**：

1. 在**首个 `:`(first `:`)** 处切分为时间组件（左侧 MUST 非空）与路径短语（右侧 MUST 非空）：缺失 `:`、时间组件为空或路径短语为空均记 `invalid-locator`；时间组件 MUST 不含 `:`，路径短语中 `:` 之后的字符是合法字面数据；
2. 在路径短语的**首个未转义 `#`** 处切分为路径短语与可选锚点短语（至多一个锚点；`#` 字面数据必须先编码为 `%23`；锚点短语中再次出现未转义 `#` 即多个锚点，记 `invalid-locator`）；
3. 在锚点短语的**首个 `=`** 处切分为锚点种类与锚点值（只有首个 `=` 是分隔符，值内 `=` 为字面数据）；
4. 按封闭转义规则解码路径与锚点值；
5. 对解码后的路径做路径安全校验（见本章下文）；
6. 判定锚点种类与空值语法（空值、缺 `=`、未知种类、多个锚点均记 `invalid-locator`；非空值的语义判据归本页 `Content Anchors and Content Identity(内容锚点与内容标识)` 节）。

**封闭转义(closed escaping)**：百分号编码 MUST 且仅 MAY 用于 `%` → `%25` 与 `#` → `%23` 两个字符，十六进制数字 MUST 大写；`%` 与 `#` 在路径与锚点值中都必须以该编码出现。任何其他 `%XX`（含小写十六进制、解码为其他字符）、孤立 `%`、二次解码或未转义 `#` 一律记 `invalid-locator`，MUST NOT 静默规范化。**单次解码(single decode)**：`%2523` 解码为字面三字符 `%23`，不再继续解码为 `#`。路径中的 `/`、`@`、`:`（首个 `:` 之后）、空格、Unicode 与锚点值中的 `@`、`:`、空格、Unicode、`=` 均按字面保留并可往返；不做大小写折叠(case folding)或 Unicode 归一化(NFC/NFD normalization)。

**结构化等价形态(structured equivalent form)**：结构化字段形态与文本等价：必填时间组件字段与路径字段，可选单一锚点对象（种类 + 已解码值），可选内容标识字段（独立于文本定位语法）。`resolve` 结构化输入仅提供内容标识而缺时间/路径字段时是畸形结构化输入的具名例外（按 `invalid-locator` 退出 1 拒绝，不按畸形结构化输入退出 2）。

**往返与 format 边界(round-trip and format boundary)**：`x` 指规范结构化位置值（时间组件为完整小写提交对象 ID、已解码合法路径、可选规范锚点；**不含内容标识**）——`parse(format(x)) == x` MUST 成立，`format` 输出规范文本形态（最小必要转义：路径与锚点值仅 `%`/`#` 编码为 `%25`/`%23` 且大写，`line` 无前导零），且对以规范时间组件构成的合法输入 `s`，`format(parse(s))` MUST 产生规范文本形态。`format` MUST 只接受规范时间组件，拒绝缩写提交、大写/混合大小写十六进制、`HEAD`/branch/tag 与非规范时间组件，以及未知种类、空值、`line` 非 `[1-9][0-9]*`、`symbol` 非 ASCII 标识符等非法锚点 → `invalid-locator`（退出 1）；拒绝非法路径 → `unsafe-path`（退出 1）；畸形结构化输入（非 JSON、非 JSON 对象、缺必填字段、类型错误、未知键、携带 `content_identity`）→ 退出 2。`format` MUST NOT 静默升级、解析或降级为完整提交 ID，不访问仓库，不使用 `anchor-unresolvable`。对含可变时间变体的合法输入，`parse` 成功并按无仓库词法类别披露输入类别（不归一化），但 `format` 拒绝，须先 `resolve` 归一化为完整提交 ID 后再格式化。

**与 pinning locator 的兼容**：既有 `path#Heading` pinning locator 的语法与行为 MUST 保持兼容，不被改写，也不因本机制被要求携带时间组件；仅含 `path#Heading` 而无时间组件的输入不是合法时空定位（归 pinning owner 处理）。

**路径安全(path safety)**：解码后的路径 MUST 被校验并拒绝下列形态：绝对路径 / 前导 `/`、前导 `./`、任意 `.` 或 `..` 段、空段、尾斜杠、反斜杠 `\`、NUL 与控制字符（`ord < 0x20` 或 `0x7F`）→ 一律记 `unsafe-path`（退出 1）。检查顺序固定，MUST NOT 静默清理后继续；空路径属上文语法失败记 `invalid-locator`。

**精确树匹配(exact tree matching)**：路径匹配 MUST 只经 Git 树对象按字节/码点精确匹配——不遍历文件系统、不跟随符号链接、不做大小写折叠、不做 NFC/NFD 归一化、不跟随重命名历史（缺失即 `path-absent`）。子进程调用 MUST 使用 argv 数组而非 shell 插值。

**可接受时间输入与词法分类(accepted time inputs and lexical categories)**：可接受时间输入封闭为三类，`parse` 的无仓库词法分类只按下述规则判定，**不归一化**、不做对象格式核对或唯一性解析；对象格式核对、唯一性解析与归一化为完整小写提交对象 ID 的职责只归 `resolve`/`check`：

- **`full-commit`**：完整提交对象 ID 形状——**恰 40 或 64 位小写 ASCII 十六进制字符**（`[0-9a-f]`）；与目标仓库实际对象格式无关。
- **`abbreviated-commit`**：缩写提交形状——**长度 ≥4 且长度不为 40/64 的小写 ASCII 十六进制字符**（`[0-9a-f]`）串。
- **`mutable-ref`**：其余可接受时间输入——`HEAD`、branch 名、轻量或 annotated tag 名（剥离到提交），以及大写或混合大小写十六进制等不属上述提交 ID 形状的可接受 token；大写/混合大小写十六进制不属提交 ID 类，按 `mutable-ref` 候选披露。

**被拒绝的时间表达式(rejected expressions)**：区间（`base..head`）、相对 revision 表达式（`~`、`^` 等）、reflog 选择符（`@{...}`）及其他 revision 表达式、空白/控制字符、`?`、`*`、`[`、`\`、前导 `-`、前导/尾随 `/`、`//`、`.lock` 后缀一律记 `invalid-locator`（退出 1）；时间 token MUST 非空且不含 `:`。

## Content Anchors and Content Identity(内容锚点与内容标识)

**内容锚点(content anchor)**：可选且每个定位符至多一个；种类封闭为 `line` / `heading` / `symbol`。锚点值 MUST 先按封闭转义规则解码后再判定。

- **`line`**：值 MUST 为无符号、无前导零的 ASCII 十进制 1-based 正整数（`[1-9][0-9]*`）；目标 blob MUST 按 LF（`\n`）切行，末尾换行不产生额外空行，空 blob 行数为 0；值非法（0、负数、前导零、非十进制、含空白）或行号越界 → `anchor-unresolvable`（退出 1）；空值 `#line=` → `invalid-locator`；成功时解析位置为第 n 行（1-based）。
- **`heading`**：匹配规则 MUST 与既有 `path#Heading` locator 同源（owner：`shared/definitions/pinning-definitions.md` § 定位符；执行实现：`scripts/python/pin-audit.py::_heading_texts` 与 `HEADING_RE = ^(#{1,6})\s+(.*?)\s*$`）——逐行取行首 `#` 运行加空白后的标题文本并去首尾空白，与解码后的 `<text>` 逐字相等（区分大小写、不做 Unicode 归一化），在目标 blob 中恰出现一次；0 次或多次 → `anchor-unresolvable`（退出 1）；标题值中的 `#`/`%` 分别以 `%23`/`%25` 转义；空值 `#heading=` → `invalid-locator`；本引擎 MUST NOT 修改 pin-audit 或其 4 份事实/finding 集。
- **`symbol`**：解码后的值 MUST 为 ASCII 标识符形态 `[A-Za-z_][A-Za-z0-9_]*`，并按最大连续 `[A-Za-z0-9_]` 片段作为整标识符字面出现（两侧不紧邻 `[A-Za-z0-9_]`），在目标 blob 全文（含注释与字符串文本）恰命中一次；0 次、多次或非标识符形态 → `anchor-unresolvable`（退出 1）；MUST NOT 做语言特定解析、作用域判定或注释/字符串排除；空值 `#symbol=` → `invalid-locator`。

**锚点语法与错误分区**：空锚点值、缺失 `=`、未知种类、多个锚点或未转义 `#` 一律记 `invalid-locator`；非空但不满足种类判据或无法唯一命中记 `anchor-unresolvable`（退出 1）。**`format` 的非法锚点**（未知种类、空值、`line` 非 `[1-9][0-9]*`、`symbol` 非 ASCII 标识符等语法/种类/形状违规）记 `invalid-locator`（退出 1），不访问仓库，且永不使用 `anchor-unresolvable`。

**二进制与非 UTF-8(binary / non-UTF-8)**：任何锚点种类均要求目标 blob 可严格解码为 UTF-8 且不含 NUL 字节；严格 UTF-8 解码失败或含 NUL 时，带锚点记 `anchor-unresolvable`（退出 1），不带锚点时仍可解析路径并回报 blob 对象 ID。

**内容标识(content identity)**：可选且独立的 Git blob 对象 ID（完整小写十六进制，长度随仓库对象格式：`sha1` 40 / `sha256` 64）。它 MUST NOT 出现在规范文本定位语法内，MUST NOT 参与 `parse(format(x)) == x` 比较，MUST NOT 替代空间组件或时间组件；结构化输入只提供内容标识而无空间+时间组件时按 `invalid-locator` 拒绝（退出 1，畸形结构化输入的具名例外，不归 exit 2）。仅在结构化输入显式提供且格式合法时与解析出的 blob 对象 ID 比对，不等记 `content-mismatch`（退出 1）；格式非法的内容标识属结构化输入错误（退出 2）；未提供时不做任何内容一致声称。

## Time, Object and Repository Semantics(时间、对象与仓库语义)

**输入类别披露与归一化(input category and normalization)**：时间输入按无仓库词法规则归入封闭类别并披露：`full-commit`（恰 40/64 位小写十六进制字符）、`abbreviated-commit`（≥4 位且非 40/64 位的小写十六进制字符）、`mutable-ref`（其余可接受输入，含大写或混合大小写十六进制，以及 `HEAD`、branch、轻量或 annotated tag）。`parse` 只分类、**不归一化**；归一化为完整小写提交对象 ID MUST 只在 `resolve`/`check` 执行。

**对象格式与时间解析(object format and time resolution)**：仓库对象格式经只读 Git 查询读取（`sha1` → 40 位、`sha256` → 64 位）。完整 ID 形状但长度与仓库对象格式不符 MUST 判 `revision-unresolvable`（退出 1），不回退解释为缩写或 ref；缩写形状不短于仓库完整 ID 长度、缩写歧义、ref 不存在、非 commit 对象、annotated tag 剥离链后仍非 commit MUST 判 `revision-unresolvable`；annotated tag MUST 剥离链至提交；大写或混合大小写十六进制按 `mutable-ref` 候选解析（无同名 ref/tag 判 `revision-unresolvable`，`format` 拒绝为 `invalid-locator`）。可变 ref 在调用时对当前仓库状态解析一次、归一化为完整提交 ID 写入结果且返回后不再改变；**冻结载体只允许完整提交 ID**，可变 ref/缩写提交 MUST NOT 持久化为冻结锚点；引擎 MUST NOT fetch 或自动解析缺失对象。

**对象类型与路径目标(object types and path targets)**：时间组件 MUST 解析为提交对象；路径目标 MUST 解析为该提交树中的常规文件 blob（mode `100644`/`100755`）；路径指向树（`040000`）、符号链接（`120000`）、gitlink 子模块（`160000`）MUST 判 `not-a-file`（退出 1）；路径在该提交树不存在（含重命名不跟随、大小写/Unicode 不同）MUST 判 `path-absent`（退出 1）；只有常规文件 blob 可进入锚点或内容标识判定。

**工作区观察(workspace_observation)**：封闭四值为 `not-applicable` / `clean` / `dirty` / `absent`。`not-applicable` = 输入为不可变提交（完整或缩写），或输入为可变 ref 但解析提交不等于当前 `HEAD`，或上下文为 bare 仓库（无工作树）。仅当输入类别为 `mutable-ref`、解析提交等于当前 `HEAD` 且上下文有工作树时计算：`absent` = 工作树中该路径无目录项；`clean` = 工作树该路径为常规文件、字节内容等于解析 blob 字节、且索引以同一 blob 对象 ID 跟踪；`dirty` = 其余情形（内容字节不同、索引对象不同或未跟踪、已暂存改动、工作树路径非普通文件等）。观察 MUST 只读（nofollow `lstat`、字节比较 + 只读索引查询）且不刷新索引或写入状态；观察永不改变解析结果，解析 MUST NOT 读取工作树或索引内容作为来源。

**显式仓库上下文与只读边界(explicit repository context)**：仓库上下文 MUST 只由显式 `--repo PATH` 提供（`resolve`/`check` 必填），MUST NOT 从引擎自身路径或 `.specify/` 祖先搜索自定位；上下文非 Git 仓库或顶级目录不可解析 MUST 判 `not-a-git-repo`（退出 2）；仓库或对象存储不可读 MUST 判 `unreadable`（退出 2）；嵌套 worktree MUST 解析为其自身 gitdir/HEAD/对象库；bare 仓库可作解析上下文（观察 `not-applicable`）；缺失 commit/tree/blob 对象（浅克隆/部分克隆）MUST 判 `object-missing`（退出 1），MUST NOT fetch 或回退；只读 Git 对象查询 MUST 使用 argv 数组与固定只读环境，MUST NOT 写工作树、索引、refs 或对象库，也不得访问网络。

## Resolution and Validation Semantics(解析与校验语义)

**封闭四动作(closed four actions)**：只读确定性引擎的动作封闭为 `parse` / `format` / `resolve` / `check`，无第五动作、无子命令、无第二引擎。`parse` 是纯词法解析——接受单条文本定位符，返回 `temporal_input`、`input_category`、已解码 `path`、可选 `anchor`（`null` 或 `{kind,value}`）与原 `locator`，MUST NOT 访问任何仓库，也 MUST NOT 判定 ref/对象/锚点是否存在或可解析；合法退出 0，语法/转义/路径安全失败分别落 `invalid-locator`/`unsafe-path`（退出 1）。`format` 是规范形态序列化器——只接受规范结构化位置值 `{temporal, path, anchor?}`（规范时间组件为完整小写提交 ID，路径已解码且合法，锚点为规范锚点），输出规范文本形态；对非规范时间组件与非法锚点记 `invalid-locator`，对非法路径记 `unsafe-path`（均退出 1），MUST NOT 访问仓库、MUST NOT 使用 `anchor-unresolvable`，畸形结构化输入按输入错误退出 2。`resolve` 接受单条定位符（文本 `--locator` 或结构化 `--structured` 恰选其一）加显式 `--repo`，可选携带只用于一致性校验的内容标识，解析只经目标仓库 Git 对象库并归一化为完整小写提交对象 ID，成功输出 `resolved` 与 `commit` / `input_category` / `path` / `blob` / `anchor` / `workspace_observation`。`check` 接受一条或多条 `--locator` 加显式 `--repo`，按输入顺序逐项给出封闭结果并输出聚合摘要；全部 `resolved` 退出 0，至少一项定位符级失败退出 1。

**固定单条判定顺序与错误分区(fixed decision order and error partition)**：单条 `resolve`（及 `check` 的每一项）MUST 按固定顺序判定并在首个失败类别处停止：语法与路径安全 → 仓库上下文与时间解析（对象格式核对、缩写唯一性、annotated tag 剥离、归一化为完整提交 ID）→ 路径在提交树中的存在与对象类型（仅常规文件 blob 可继续）→ 可选锚点解析 → 可选内容标识比对；环境错误（`not-a-git-repo`/`unreadable`）与用法/输入错误先于逐条判定发生，且不得输出部分逐项 `resolved`。结果类别封闭为 11 值：`resolved`、`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`anchor-unresolvable`、`content-mismatch`、`object-missing`、`not-a-git-repo`、`unreadable`。任何非 `resolved` 类别 MUST 作为失败如实呈现，MUST NOT 伪造成功、静默降级为 `resolved` 或回退到工作树/HEAD/空值猜测；畸形结构化输入与格式非法内容标识不输出结果类别，而以 stderr 诊断退出 2；`not-a-git-repo`/`unreadable` 以结果信封呈现并退出 2。错误消息文案模板与 JSON/text 输出 schema 归 `contracts/engine-interface.contract.md`（本页不复述文案细节）。

**退出码与批量语义(exit codes and batch semantics)**：退出码固定为 `0`（请求的全部操作成功）、`1`（至少一项定位符级失败：`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`anchor-unresolvable`、`content-mismatch`、`object-missing`，含 `format` 拒绝）、`2`（用法/输入/环境错误：未声明选项、缺失或非法参数、畸形结构化输入、格式非法内容标识、空输入集合、`not-a-git-repo`、`unreadable`、声明事实缺失/损坏/失配）；多值冲突优先级 MUST 为 `2 > 1 > 0`。空输入集合 MUST 退出 2 且不得输出任何 `resolved` 或「已定位」报告；退出 2 不得输出猜测的成功信封。批量 `check` 结果 MUST 按输入顺序稳定输出并携带 0-based `index` 与原始 `locator`；重复定位符各自获得独立结果、不去重、不改变判定；`summary` 计数与逐项结果一致（`total = results 长度`、`resolved + failed = total`）；任何按内容排序的清单 MUST 按 UTF-8 字节序稳定排序。

**只读确定性与事实启动断言(read-only determinism and declaration-fact startup assertion)**：引擎 MUST 只读、离线、零写盘（含在 sibling import 之前设置 `sys.dont_write_bytecode = True`，不写文件/缓存/索引/锁/临时文件）、零网络、不 fetch、不修改任何 Git 状态（工作树、索引、refs、对象库）；只经只读 Git 对象查询（argv 数组、无 shell、固定只读环境）解析，MUST NOT 刷新索引或触发 lazy fetch。输出只由显式输入、引擎所属仓库的声明事实与目标仓库只读 Git 对象状态决定（含工作区观察所依据的只读观察），MUST NOT 依赖 mtime、当前时间、随机数、时区、区域设置、环境变量顺序、当前工作目录或文件系统遍历顺序；同一仓库状态与输入的双跑输出 MUST 逐字节一致（文本与 JSON），消息不含绝对路径/时间戳。每次动作执行前（`-h`/`--help`/`--version` 除外）引擎 MUST 经 `scripts/python/declaration_reader.py` 从引擎自身仓库加载并校验声明事实 `path-time-positioning`，将 `actions` / `anchor_kinds` / `time_input_categories` / `result_categories` / `workspace_observations` / `canonical_form_tokens` / `exit_codes` 各封闭成员集与引擎发射条件表做集合相等断言；事实缺失、损坏或失配 MUST 退出 2 且不输出结果，引擎 MUST NOT 持有第二份对外值域副本或静默默认。错误文案模板、输出 schema、Script Interface Contract 四标签 help / 单行 `--version` 与未声明选项退出 2 的精确约定见 `contracts/engine-interface.contract.md`。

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

## Framework Surface Adoption Classification(框架面采用分类)

本章把活路径引用与时间冻结引用的判据映射到框架各面类，给出逐面类可判定的分类与 MUST / MAY / MUST NOT 义务；判据的完整语义与接受形态归本页 `Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)` 节，本章只作面类映射并指向各类既有 owner。

**固定判据顺序(fixed decision order)**：

① **活路径引用(live path reference)**：引用意在指向当前 owner / 当前定义 / 当前文件位置，并预期随文件演化继续指向当前内容 → 保持空间-only(spatial-only)，MUST NOT 被要求、自动改写或追溯冻结；
② **时间冻结引用(time-frozen reference)**：引用陈述某一 Git 版本下文件内容或过去状态（dated 记录、评审 / 验证 / checkpoint / 状态脊 / seal / 历史等载体中的内容主张）→ MUST 组合空间与时间（自包含规范定位符，或同记录 / 同一明确限定小节内唯一显式不可变或已归一化提交上下文，或逐引用显式提交绑定）；
③ **混合载体(mixed carrier)**：同一载体同时包含当前态字段与 dated 内容主张时，按字段/行(field/line) 分别归类——当前态字段是活路径引用，dated 内容主张是时间冻结引用；
④ **拒绝隐式上下文(rejected implicit context)**：没有显式时间上下文而使用「当前 HEAD / 最新版本 / mtime」等措辞的写法 MUST NOT 被接受为时空定位。

**检验问句(test question)**：若目标文件在后续提交发生变化，该陈述是否仍在陈述**旧内容(old content)**？是 → 时间冻结引用；否（应继续指向当前内容）→ 活路径引用。

下表逐行给出 14 个框架面类的分类、判据、义务与既有 owner 指针：

| 面类(face class) | 分类(classification) | 可判定判据(decidable criterion) | 义务(MUST / MAY / MUST NOT) | 既有 owner 指针(existing owner pointer) |
|------------------|----------------------|----------------------------------|-----------------------------|------------------------------------------|
| `shared/definitions/`、`shared/guidelines/`、`shared/workflow/`、`shared/patterns/`、`shared/declarations/`、glossary、framework-map、instructions 的交叉引用 | 活路径引用(live path reference) | 指向当前 owner 或节锚，应随原文演化；无时间组件 | MUST 保持空间-only；MUST NOT 被要求冻结、自动改写或追溯加时间组件；仅在明确引用历史内容时 MAY 以时间冻结形态出现 | `shared/guidelines/one-source-of-truth.md`；本页 `Adjacent Concept Boundaries(相邻概念边界)` 节 |
| docs 链接与 `Source:` pointer grammar | 活路径引用(live path reference) | 路径 + 可选 `#anchor`，无时间组件，指向当前 owner；需要陈述历史内容时改用本机制 | MUST 保持无时间组件与既有 `Source:` pointer 文法；MUST NOT 重定义 `Source:` pointer 文法；MUST NOT 从既有 docs 链接自动推断时间 | `docs/concepts/documentation-model.md` § Source Pointer Grammar |
| `path#Heading` pinning locator 与 pin 声明 / pin-audit | 活路径引用（空间-only locator） | 路径 + 标题锚点，无时间组件；pin-audit 只解析活载体 | MUST 保持既有语法、语义与既有事实与 finding 集不变；MUST NOT 追加时间组件或作为时空定位符重写；不作为时空定位符 | `shared/definitions/pinning-definitions.md` § 定位符；`scripts/python/pin-audit.py` |
| `path:line` 文件行引用 | 活路径引用(live path reference) | 路径 + 行号，无时间组件；嵌在 dated 冻结记录中时由该记录上下文绑定 | MUST 保持既有校验与语义；MUST NOT 重定义；作为冻结主张时 MUST 按本页 `Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)` 节绑定时间 | `shared/guidelines/checklist-methodology.md` § file-line |
| 技能引用（bare / slash / at / `skill:` / 路径） | 活路径 / 名称归一化引用(live reference) | 归一化到技能或命令面，不定位文件内容 | MUST 按既有语法归一化；MUST NOT 被视为时空定位或改成冻结形态；MAY 作为普通路径出现在 dated 记录的上下文绑定中 | `shared/definitions/skill-reference-definitions.md` |
| 证据 `findings.json` / `evidenceRefs` 与 test-evidence dated 记录 | 混合载体(mixed)：合同字段为活指针；dated 证据的内容主张为时间冻结引用 | `evidenceRefs` 为仓库相对路径或不可逆哈希；记录对某提交内容的断言属 dated record | 合同形状 MUST 不变；dated 证据声明某版本内容时 MUST 以自包含定位符或同记录显式提交上下文绑定；MUST NOT 回溯改写旧证据 | `skills/internal/collect-evidence/references/evidence-contract.md`；`scripts/python/evidence-utils.py` |
| journal 指针 `persistent:<kind>:<target>[#<anchor>]` / `runtime:<kind>:<target>` 与 `commit:<sha>` | 现有单组件指针文法不变；journal 为 dated 记录 | `persistent:commit:<sha>` 时间-only、路径指针空间-only；并列出现不等于组合定位符 | MUST 保持既有指针文法与封闭 `pointer_kinds`；journal 中的文件内容主张 MUST 以自包含定位符或该记录 / 条目显式提交上下文绑定；MUST NOT 重定义 journal 文法 | `shared/declarations/facts/journal-format.yaml`；`scripts/python/journal-utils.py` |
| 评审记录 `review.md`（`REVIEW_BASE` / `REVIEW_HEAD`）、验证记录 `verification.md`（`baseline_commit`）、checkpoint（`checkpoints/*.md`）、状态脊（`stage_base_commit` / `spine_stage_base_commit`）、seal 回执（`pinned_commit`） | 时间冻结引用(time-frozen reference)（dated 记录载体） | 对某一提交下内容或状态的主张；字段为记录级显式时间上下文 | MUST 使路径内容主张绑定到该记录唯一不可变或已归一化提交上下文，或使用自包含规范定位符；多提交（base+head）记录 MUST 逐路径绑定对应提交；MUST NOT 把可变 ref 或缩写提交写入冻结锚点；既有字段与格式 MUST 不变 | `skills/external/sdd-loop-driver/references/stage-prompts.md`；`skills/external/sdd-loop-driver/references/state-awareness.md`；`scripts/python/loop-state.py`；`scripts/python/seal-utils.py` |
| feature 注册表 / 详情、register 的 dated 记录与 Status Tracking 行 | 混合载体(mixed)：当前态字段活引用；dated 记录内容主张时间冻结引用 | 当前 Spec Path / 详情链接 / owner 指针是活引用；dated 行对过去内容的主张属 dated record | 当前态字段 MUST 保持活引用；新建或修改的 dated 内容主张 MUST 按本页 `Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)` 节绑定时间；MUST NOT 回溯改写既有 dated 行 | `.specify/features.md`；`.specify/features/<ID>.md`；`shared/workflow/feature-integration.md` |
| history / session / knowledge / memory 记录 | 时间冻结引用(time-frozen reference)（dated 记录） | 记录过往会话、知识或决策时对文件内容的引用 | 新建或修改的内容主张 MUST 使用自包含定位符或同记录显式提交上下文；布局与文法 MUST 不变；MUST NOT 回溯重写 | `.specify/history/`、`.specify/session/`、`.specify/knowledge/` |
| Anchor / Goal 定义（`.specify/anchoring/`、`.specify/goals/`） | 活路径引用(live path reference) | 活撰写定义，引用当前档案 | MUST 保持活路径引用；MUST NOT 被强制冻结；MAY 在 dated 记录中作为路径引用由记录上下文绑定 | `shared/definitions/anchor-definitions.md`；`shared/definitions/goal-definitions.md` |
| 依赖版本 pin（`pyproject.toml` 等） | 非时空定位(non-path-time-positioning)（版本约束） | 工具或依赖版本，不是文件内容定位 | MUST NOT 被当作路径时空定位符或要求时间组件；MAY 按既有依赖管理语义维护 | `pyproject.toml` |
| 提交与区间引用（`commit:<sha>`、`base..head`、`REVIEW_BASE` / `REVIEW_HEAD`） | 时间-only 身份或区间引用(temporal-only / interval) | 只标识提交或区间，不指向具体路径内容；不可变提交可作记录级上下文；区间不是单文件时间组件 | MUST 保留既有 diff / review 语义；区间 MUST NOT 作为本机制时间组件（`invalid-locator`）；MAY 作同记录上下文（`Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)` 节） | `skills/external/sdd-loop-driver/references/stage-prompts.md`；`shared/workflow/acceptance-hardening.md` |
| commands / templates / skills / agents 指令面 | 活指令文本(live instruction face) | 引用 owner 或路径应始终指向当前规范 | MUST 保持自身路径引用为活引用；写入或核验冻结引用的指令 MUST 以指针引用概念 owner `shared/definitions/path-time-positioning-definitions.md`（适用处引用引擎 `scripts/python/path-time-positioning.py` 的 `check`）；MUST NOT 复制 owner 判据或强制冻结活引用 | 模板 / 技能 / 代理指令各自的既有 owner；本页 `Compatibility, Migration and Non-Goals(兼容、迁移与非目标)` 节 |

**分类约束(constraints)**：本表 MUST NOT 与活路径 / 时间冻结判据矛盾，MUST NOT 要求冻结活路径引用，MUST NOT 禁止时间敏感面使用同记录上下文绑定形态，MUST NOT 重定义任何既有指针前缀或文法，也 MUST NOT 发明第二套指针文法；既有文法（`path`、`path#Heading`、`path:line`、`evidenceRefs`、`commit:<sha>`、`runtime:*`、`persistent:*`、`Source:` pointer、技能引用）保持原样。新义务只适用于新建或修改的内容，不回溯回填。

## Compatibility, Migration and Non-Goals(兼容、迁移与非目标)

**既有载体与指针文法不变(compatibility)**：下列既有载体与指针文法 MUST 保持原义与既有格式，MUST NOT 被重定义、改写或复制为第二套文法：`verification.md` 的 `baseline_commit` 与 SC 行；`review.md` 的 `REVIEW_BASE` / `REVIEW_HEAD`；状态脊的 `stage_base_commit` / `spine_stage_base_commit`；seal 回执的 `pinned_commit`；journal 的 `persistent:` / `runtime:` 指针文法与封闭 `pointer_kinds`；证据 `findings.json` 与 `evidenceRefs` 合同；feature 注册表列结构；history / memory（含 session / knowledge）布局；docs 的 `Source:` pointer 文法；pinning 的 `path#Heading`；`path:line`；技能引用语法；以及 `base..head` 区间语义。既有活路径引用继续有效且保持空间-only，既有时间冻结载体按其记录级上下文继续有效。

**迁移范围(migration)**：本机制 MUST NOT 对既有 spec、docs、features、history、session、knowledge、evidence、journal 与 dated 记录做全仓重写或回溯回填(no repo-wide rewrite or backfill)；新义务只适用于新建或修改的内容；既有 `base..head` 区间语义与 review / acceptance 归属不变；模板与指令面更新后使未来输出自然合规，既有守卫断言 MUST NOT 被削弱。

**非目标(non-goals)**：本机制 MUST NOT 引入第二套存储、注册表、数据库、常驻服务、调度器、队列、缓存、持久索引或账本、运行时平台或第三方依赖；MUST NOT 访问网络、自动 fetch、修改 Git 历史或 push；MUST NOT 新增 `/speckit.*` 命令或技能、守护进程或新的强制工作流门(forced gate)；MUST NOT 回溯重写既有记录或改变既有 owner 语义；MUST NOT 接受区间或相对 revision 表达式作为单文件时间组件；MUST NOT 跟随重命名历史；不做 `git blame` 语义；不做语言特定符号解析；MUST NOT 以 mtime 或「最新 HEAD」作时间定位；MUST NOT 强迫冻结活路径；内容哈希或内容标识 MUST NOT 替代时空定位，也不从哈希反推路径或内容位置。

## Declarations and Engine Pointers(声明事实与引擎指针)

**语义 owner 指针(semantic owner pointer)**：本文件 `shared/definitions/path-time-positioning-definitions.md`（运行时镜像 `.specify/shared/definitions/path-time-positioning-definitions.md`）是「文件路径的时空定位」的单一语义 owner(single semantic owner)；其他位置 MUST 只按路径或节锚引用本页，MUST NOT 提供第二定义点或复述本页的闭集、表格或判据。

**最小声明事实指针(declaration fact pointer)**：机器可读的封闭值域由唯一最小声明事实 `shared/declarations/facts/path-time-positioning.yaml`（登记于 `shared/declarations/contract.yaml`；运行时镜像 `.specify/shared/declarations/facts/path-time-positioning.yaml`）单一声明，并经 `scripts/python/declaration_reader.py` 读取。各封闭值域的成员只在声明事实出现一次；本页与引擎不复述第二份成员清单，只以指针抵达。

**只读确定性引擎指针(read-only deterministic engine pointer)**：唯一引擎为 `scripts/python/path-time-positioning.py`（运行时镜像 `.specify/scripts/python/path-time-positioning.py`），是显式调用、只读、离线、确定性的解析与校验工具，具有四个封闭动作；其动作语义、输出 schema、错误模板与退出码语义归本页 `Resolution and Validation Semantics(解析与校验语义)` 节及声明事实拥有，代码不持有第二份对外值域副本。

**事实启动相等断言(declaration fact startup equality assertion)**：引擎在每次动作执行前（`-h` / `--help` / `--version` 除外）经 `scripts/python/declaration_reader.py` 从引擎所属仓库加载并校验声明事实 `path-time-positioning`，把各封闭成员集与引擎自身的最小发射条件表做集合相等断言(equality assertion)；事实缺失、损坏、结构不合或任一项失配 MUST 以退出 2 失败关闭且不输出结果，MUST NOT 静默默认或返回成功。

**镜像与复制指针(mirror and replication pointers)**：框架源改动先落 `shared/` 与 `scripts/`；运行时镜像经 `scripts/python/sync-mirrors.py` 生成且与本页、声明事实、引擎各自逐字节一致（`.specify/shared/definitions/path-time-positioning-definitions.md`、`.specify/shared/declarations/facts/path-time-positioning.yaml`、`.specify/scripts/python/path-time-positioning.py`），MUST NOT 手改镜像；分发与副本沿用既有生成器，不新增第二套投影机制。

**无第二机制成员(non-membership of any second mechanism)**：本概念的全部机制成员恰为语义 owner 本页、单一声明事实 `shared/declarations/facts/path-time-positioning.yaml`、单一引擎 `scripts/python/path-time-positioning.py` 与既有面的最小指针接线、登记与守卫；MUST NOT 存在第二套存储、注册表、数据库、服务、调度器、队列、缓存、持久索引、依赖、第二引擎或第二定义点。
