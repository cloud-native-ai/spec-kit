# 文件时空坐标(File Space-Time Coordinate)

> 历史来源(historical provenance)：本概念在历史交付 `135-path-time-positioning` 中曾以旧复合名与旧坐标协议出现；本页原地演进，并声明本坐标协议定义取代该历史交付的坐标协议定义，历史交付记录只读保留。

## Owner Declaration(所有者声明)

本文件是「文件时空坐标(File Space-Time Coordinate)」概念的**单一真源(single source of truth)**：框架源位于 `.specify/shared/definitions/path-time-positioning-definitions.md`，运行时镜像位于 `.specify/shared/definitions/path-time-positioning-definitions.md`（由 `.specify/scripts/python/sync-mirrors.py` 生成，永不手改）。本文件拥有本概念的全部事实面，每个面的可判定规则只在本文件出现一次：

- 术语、定义与组成约束 — 本页 `Definition and Components(定义与组成)` 节；
- 活路径引用与时间冻结引用的判据与接受形态 — 本页 `Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)` 节；
- 规范形态、切分、零转义路径与往返边界 — 本页 `Canonical Form, Segmentation and Escaping(规范形态、切分与转义)` 节；
- 文件级范围与已移除维度 — 本页 `File-Level Scope and Removed Dimensions(文件级范围与已移除维度)` 节；
- 时间、对象与仓库语义 — 本页 `Time, Object and Repository Semantics(时间、对象与仓库语义)` 节；
- 解析与校验语义 — 本页 `Resolution and Validation Semantics(解析与校验语义)` 节；
- 相邻概念边界表 — 本页 `Adjacent Concept Boundaries(相邻概念边界)` 节；
- 框架面采用分类与义务 — 本页 `Framework Surface Adoption Classification(框架面采用分类)` 节；
- 兼容、迁移与非目标 — 本页 `Compatibility, Migration and Non-Goals(兼容、迁移与非目标)` 节；
- 声明事实与引擎指针 — 本页 `Declarations and Engine Pointers(声明事实与引擎指针)` 节。

**取代声明(supersession)**：本坐标协议定义（`file://<filepath>@<hash>` 文件条目定位）**取代(supersedes)** 历史交付 `135-path-time-positioning` 的坐标协议定义；该历史交付作为历史交付记录只读保留，不被改写或回退。本页文本保持 client-neutral，不引用任何特定流水线编号或规格目录。

**机器可读闭集的单一声明**：动作、时间输入类别、结果类别、工作区观察、规范形态 token 与退出码等封闭机器值域由唯一最小声明事实 `.specify/shared/declarations/facts/path-time-positioning.yaml` 拥有，并经 `.specify/scripts/python/declaration_reader.py` 读取；本页是其语义 owner，以指针抵达该事实，MUST NOT 在别处保留第二份封闭元组或闭集副本。

**指针-only 义务(pointer-only duty)**：任何其他位置（文档、模板、技能、代理指令、脚本注释、守卫）MUST 只按「路径(+ 节锚)」引用本文件或其登记事实，MUST NOT 提供本概念的第二定义点，MUST NOT 复述本页的闭集、表格或判据。既有相邻 owner 的名称、节锚与语义保持原样；对既有面的变更只允许最小 additive 指针句。

## Definition and Components(定义与组成)

**规范双语术语(canonical bilingual term)**：`文件时空坐标(File Space-Time Coordinate)`。中文核心词为「文件时空坐标」、英文核心词为「File Space-Time Coordinate」。可检索别名(aliases)至少包含：`文件的时空坐标`、`时空坐标`、`coordinate`、`file spacetime coordinate`、`spacetime coordinate`、`file coordinate`。旧名 `Path-Time Positioning（文件路径的时空定位）` 仅作框架特性历史名与来源(history only)，不作首选坐标术语。词汇表登记遵循既有 glossary 协议，以 `origin=auto` / `status=proposed` 落盘，双语指向本文件（owner），不与 Pinning / Anchor / History / Memory 等既有词条合并同义，不复制本页闭集。

**定义(definition)**：一个文件时空坐标(file space-time coordinate)定位 Git 提交树中的一个**文件条目(file entry)**——即该提交树中某个仓库根相对路径对应的常规文件 blob；它只定位文件，不定位文件内容（不定位行、标题或符号）。

**规范文本形态的三部分(three parts)**：规范文本形态为 `file://<filepath>@<hash>`，恰含三部分：

- **固定协议前缀(protocol prefix)**：字面量 `file://`（小写、大小写敏感），由协议固定，不是结构化字段，也不参与结构化键集；
- **文件路径(filepath)**：仓库根相对 POSIX 文件路径(repo-root-relative POSIX path)，零转义按字面承载，不含仓库身份；
- **Git 版本标识(hash / Git version identifier)**：可被确定性解析为恰好一个提交对象 ID 的输入，与文件路径以字面 `@` 分隔。

**结构化值(structured value)**：结构化值 MUST 恰为两键 `{filepath, hash}`；协议前缀由协议固定、不是字段(not a field)且不参与键集；携带 `locator`、`prefix` 等未知键属畸形结构化输入（退出 2）。

**不包含的维度(removed dimensions)**：本概念 MUST NOT 包含 anchor、selector 或内容标识(content identity)维度：不存在 `#line=`、`#heading=`、`#symbol=` 或 `[#<selector>]` 定位符，也不存在内容标识/内容摘要字段。

**明确性与对象库(determinism)**：定位的「明确」以对 Git 对象库(Git object store)的确定性解析为准——解析只读取解析提交对象的树与 blob，不以文件系统当前内容、文件修改时间(mtime) 或「最新 HEAD」猜测；同一仓库状态与输入下输出逐字节一致，且不改写任何 Git 状态。

**仓库身份不内嵌(repository identity is not embedded)**：仓库身份 MUST NOT 内嵌于坐标；坐标在哪个仓库上下文中解析，由显式仓库上下文（`--repo`）决定。

## Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)

本概念只定位**文件条目(file entry)**（定位文件本身，不定位文件内容），并把对文件条目的引用分为两类，按固定判定顺序给出封闭裁决。

**判据顺序(fixed decision order)**：① 若引用意在指向**当前 owner / 当前定义 / 当前文件位置**，并预期随文件演化继续指向当前文件 → **活路径引用(live path reference)**；② 若引用陈述的是**某一 Git 版本下文件条目或其过去状态**（dated 记录、评审、验证、checkpoint、状态脊、seal 回执、历史与会话记录等载体中的内容主张）→ **时间冻结引用(time-frozen reference)**；③ **混合载体(mixed carrier)** 按字段/行(field/line) 分别归类——当前态字段是活路径引用，dated 内容主张是时间冻结引用；④ 没有显式时间上下文而使用「当前 HEAD / 最新版本 / mtime」等措辞的写法 MUST NOT 被接受为文件时空坐标。

**检验问句(test question)**：若目标文件在后续提交发生变化，该陈述是否仍在陈述**旧内容(old content)**？是 → 时间冻结引用；否（应继续指向当前文件）→ 活路径引用。

**活路径引用(live path reference)**：MUST 保持空间-only(spatial-only)，MUST NOT 被要求、自动改写或追溯加上时间组件；既有活引用（owner 指针、docs 链接与 `Source:` pointer、`path#Heading` pinning locator、`path:line`、技能引用等）保持原样。

**时间冻结引用(time-frozen reference)**：MUST 组合文件条目路径与时间，且只以两种**接受形态(accepted forms)** 之一表达：

- **(a) 自包含(self-contained)**：使用规范文件时空坐标（`file://<filepath>@<hash>`）或等价的结构化字段形态 `{filepath, hash}`；
- **(b) 上下文绑定(context-bound / record-level)**：同一记录或同一明确限定小节内存在**唯一**显式时间上下文，且该字段为**不可变(immutable)** 完整提交 ID 或其**已归一化(normalized)** 完整提交 ID（如 `REVIEW_BASE` / `REVIEW_HEAD`、`baseline_commit`、`stage_base_commit` / `spine_stage_base_commit`、`pinned_commit` 或 dated 记录显式提交字段）；该范围内的路径按该提交解析。

**多提交(multi-commit) 记录**：单一记录级上下文不足以绑定（如 base/head 双区间、多提交范围或同时出现 base 与 head 字段）时，每个路径引用 MUST 显式绑定到对应提交（自包含规范文件时空坐标或逐引用显式提交字段/限定小节）。

**拒绝形态(rejected forms)**：无显式时间上下文而暗示「当前 HEAD」「最新版本」「mtime」的写法 MUST NOT 被接受；**冻结记录 MUST NOT 持久化可变 ref(mutable ref)、缩写提交(abbreviated commit)或非完整提交 ID** 作为时间锚点。

**不回溯重写(no retro rewrite)**：新义务只适用于新建或修改的内容；既有记录（spec、docs、features、history、session、knowledge、evidence、journal 与 dated 记录）MUST NOT 被回溯改写或回填，既有 `base..head` 区间语义与 review/acceptance 归属不变。

## Canonical Form, Segmentation and Escaping(规范形态、切分与转义)

**规范文本形态(canonical text form)**：`file://<filepath>@<hash>`，恰含三部分：固定协议前缀 `file://`、仓库根相对 `<filepath>`、以字面 `@` 分隔的 Git 版本标识 `<hash>`。本协议只定位文件条目，规范形态 MUST NOT 含 anchor、selector 或内容标识(content identity)维度。

**固定字面前缀(fixed literal prefix)**：协议前缀 MUST 为固定字面量 `file://`（小写、大小写敏感），紧跟仓库根相对 `<filepath>`。前缀后 MUST NOT 解析 RFC file URI 的 authority/host 分量：`file://host/path@<hash>` 中的 `host/path` 即仓库根相对 filepath（若提交树无该路径则 `path-absent`）；`file:///abs@<hash>` 的前缀后 filepath 以 `/` 开头，按路径安全判 `unsafe-path`。任何不以该字面前缀开头的输入（含旧形态 `<commit-id>:<path>`、`<40hex>:<path>` 与其他 scheme）MUST 判 `invalid-locator`（退出 1），消息 `missing scheme prefix 'file://'`，无兼容分支、自动转换或降级。

**last-`@` 切分(last-`@` segmentation)**：精确匹配前缀 `file://` 后，余下字符串 MUST 在**最后一个 `@`（从右往左 / last `@`）** 处切分为 `<filepath>`（左）与 `<hash>`（右），两侧 MUST 均非空。缺失 `@`、空 filepath（`file://@<hash>`）或空 hash（`file://path@`）MUST 判 `invalid-locator`（退出 1），消息分别为 `missing '@' separator`、`empty filepath component`、`empty hash component`。`<filepath>` MAY 含字面 `@`（如 `file://user@host/file.py@<hash>` 解析 filepath `user@host/file.py`）；`#` 不是坐标分隔符。

**零转义字面 filepath(zero-escaping literal filepath)**：本协议 MUST 不存在百分号转义层（no escaping / zero-escaping）：`<filepath>` 按字面原样承载；`#`、`:`、`@`、`%`、空格、Unicode、`[`/`]`、`{`/`}` 均为普通字面字符，MUST NOT 被编码、解码、二次解码或静默规范化（`%25`/`%23` 按字面三字符处理，不单次或二次解码）；MUST NOT 做大小写折叠或 Unicode 归一化。`file://a@{1}/b@<hash>` 的 filepath `a@{1}/b` 合法（filepath 侧花括号为字面字符）。

**路径安全(path safety)**：切分后的 `<filepath>` MUST 通过路径安全校验：MUST NOT 为绝对路径或前导 `/`、MUST NOT 以 `./` 开头、MUST NOT 含 `.` 或 `..` 段、MUST NOT 含空段（`//`）或尾斜杠 `/`、MUST NOT 含反斜杠 `\`、NUL 或控制字符（`ord < 0x20` 或 `0x7F`，含孤立代理项）。违规 MUST 判 `unsafe-path`（退出 1），消息取固定模板：`absolute path`、`leading './'`、`'.' segment`、`'..' segment`、`empty path segment`、`trailing slash`、`backslash in path`、`NUL character in path`、`control character in path`。检查顺序固定且 MUST NOT 静默清理后继续；空 filepath 属切分语法失败记 `invalid-locator`。

**hash token 词法规则(hash token lexical rules)**：`<hash>` MUST 非空；MUST NOT 含 `:`、`#`、`{`、`}`、空白或控制字符；MUST NOT 为区间（`base..head`）、相对 revision 表达式（`~`/`^`）、reflog 选择符（`@{...}`）、通配符（`?`/`*`/`[`/`]`）、反斜杠 `\`、前导 `-`、前导或尾随 `/`、`//` 或 `.lock` 后缀。`<hash>` 位置含 `#` 或 `[`（包括 `#line=3`、`#heading=`、`#symbol=` 尾部与 `[#<selector>]` 作为定位符组成部分）MUST 判 `invalid-locator`（退出 1），消息 `selector is not part of a file coordinate`；其余违反 MUST 判 `invalid-locator`（退出 1），消息 `unsupported temporal expression`。`<filepath>` 中的字面 `#` 只作文件名字符，不构成 selector。`{`/`}` 禁用使文本与结构化输入对称拒绝 reflog：文本 `file://src/app.py@HEAD@{1}` 经末位 `@` 切分得 hash `{1}`，结构化 `{"filepath":"src/app.py","hash":"HEAD@{1}"}` 得 hash `HEAD@{1}`，两者均判 `invalid-locator`（消息 `unsupported temporal expression`，退出 1）。旧格式与 selector 形态一律拒绝：本能力于 2026-12-22 刚合入、尚无历史持久坐标需要兼容，明确拒绝可避免两套格式并存造成混淆。

**时间输入无仓库词法分类(accepted time inputs)**：`parse` 只按无仓库词法规则把 `<hash>` 归入三类并披露 `input_category`，不归一化、不访问仓库：`full-commit`（恰 40 或 64 位小写 ASCII 十六进制 `[0-9a-f]`）、`abbreviated-commit`（长度 ≥4 且不为 40/64 的小写十六进制串）、`mutable-ref`（其余可接受 token，含 `HEAD`、branch、轻量或 annotated tag 与大写/混合十六进制）。

**结构化值(structured value)**：结构化输入 MUST 恰为两键 `{filepath, hash}`，协议前缀由协议固定、不是字段且不参与键集；`locator`/`prefix` 等未知键（含已移除的 `anchor`/`selector` 与内容标识(content identity) 键）属畸形结构化输入（退出 2）。`filepath`/`hash` 为空串或非法值属定位符级失败（`invalid-locator`/`unsafe-path`，退出 1）。

**往返与 format 边界(round-trip and format boundary)**：对规范结构化值 `x = {filepath, hash}`（`hash` 为完整小写 40/64 位 `[0-9a-f]`，`filepath` 合法且零转义）MUST 满足 `parse(format(x)) == x`：`format` 输出 `file://<filepath>@<hash>` 字面形态（不转义、不归一化、不改写路径），`parse` 返回原样字面 `filepath` 与输入 `hash`；对规范文本 `s`，`format(parse(s))` MUST 产出规范文本形态。`format` MUST 只接受完整小写 40/64 位 commit hash（不访问仓库），拒绝缩写提交、可变 ref、大写/混合十六进制或 hash 含 `#`/`[`（selector 形态取消息 `selector is not part of a file coordinate`；其余非规范时间取 `non-canonical temporal component`）→ `invalid-locator`（退出 1）；拒绝非法路径 → `unsafe-path`（退出 1）；畸形结构化输入 → 退出 2。`format` MUST NOT 静默升级、归一化或访问仓库。

**精确树匹配(exact tree matching)**：路径匹配 MUST 只经 Git 树对象按字节/码点精确匹配——不遍历文件系统、不跟随符号链接、不做大小写折叠、不做 NFC/NFD 归一化、不跟随重命名历史（缺失即 `path-absent`）。子进程调用 MUST 使用 argv 数组而非 shell 插值。

## File-Level Scope and Removed Dimensions(文件级范围与已移除维度)

**文件条目定位对象(file entry positioning)**：文件时空坐标的定位对象 MUST 严格是 Git 提交树中的一个文件条目(file entry)——解析提交树中该仓库根相对路径的**常规文件 blob(regular file blob)**，模式为 `100644` 或 `100755`。路径指向树（`040000`）、符号链接（`120000`）或 gitlink 子模块（`160000`）MUST 判 `not-a-file`（退出 1）；路径在该提交树不存在 MUST 判 `path-absent`（退出 1）。空文件与二进制/非 UTF-8 文件仍是可解析的文件条目（返回 blob 对象 ID，不做文本解码）。

**已移除维度(removed dimensions)**：本协议 MUST 彻底移除 `anchor`、`selector` 与内容标识(content identity)维度：坐标语法、结构化值、声明事实、结果类别与引擎面均 MUST NOT 包含 `anchor`/`selector`/内容标识(content identity) 键、`#line=`、`#heading=`、`#symbol=` 或 `[#<selector>]`；结构化输入携带这些键属未知键，按畸形结构化输入（退出 2）拒绝，MUST NOT 保留仅内容标识的例外分支。

**旧格式与 selector 形态拒绝(legacy and selector rejection)**：任何 selector 形态输入（`#…` 后缀出现在 `<hash>` 位置或坐标尾部、`[#<selector>]` 作为定位符组成部分）与旧格式 `<40hex>:<path>`（含 `<commit-id>:<path>` 与带 `#line=`/`#heading=`/`#symbol=` 的旧坐标）在文本定位符动作 `parse`/`resolve`/`check` 中 MUST 一律判 `invalid-locator`（退出 1）；selector 形态消息为 `selector is not part of a file coordinate`，缺 `file://` 前缀的旧格式消息为 `missing scheme prefix 'file://'`；MUST NOT 自动转换、兼容接受或降级。裁决理由：本能力于 2026-12-22 刚合入、尚无历史持久坐标需要兼容，明确拒绝旧格式可避免两套格式(dual-format)并存造成混淆(confusion)，是「不易混淆、易用」的关键。

**字面 `#` 与 filepath 字符(literal `#` in filepath)**：在零转义规则下，`<filepath>` 中的字面 `#`（如 `p#q`、`p#line=1`）只作文件名字符，MUST NOT 被当作 selector 或坐标分隔符；selector 只在 `<hash>` 位置或坐标尾部出现 `#`/`[` 时成立。

**文件内部定位归相邻机制(file-internal delegation)**：文件内部的行/标题定位 MUST 归既有相邻机制 `path:line` 与 `path#Heading` pinning（语义与格式不变，按既有 owner 指针抵达）；本协议只定位文件条目，不越界、不复制其规则。

## Time, Object and Repository Semantics(时间、对象与仓库语义)

**封闭时间输入类别与词法分类(closed time input categories and lexical classification)**：`<hash>` 输入在无仓库词法层封闭为三类并披露 `input_category`：`full-commit`（恰 40 或 64 位小写 ASCII 十六进制 `[0-9a-f]`）、`abbreviated-commit`（长度 ≥4 且不为 40/64 的小写 ASCII 十六进制串）、`mutable-ref`（其余可接受 token，含 `HEAD`、branch、轻量或 annotated tag 以及大写/混合大小写十六进制）。`parse` 只按该无仓库词法规则分类与披露，不访问仓库、不归一化，也不判定 ref/对象可解析性；归一化为完整小写提交对象 ID 只在 `resolve`/`check` 执行。

**对象格式与时间解析(object format and time resolution)**：仓库对象格式经只读 Git 查询读取（`sha1` → 完整 ID 40 位、`sha256` → 完整 ID 64 位）。完整 ID 形状但长度与仓库对象格式不符 MUST 判 `revision-unresolvable`（退出 1），不回退解释为缩写或 ref；缩写形状不短于仓库完整 ID 长度、缩写歧义、ref 不存在、非 commit 对象、annotated tag 剥离链后仍非 commit MUST 判 `revision-unresolvable`（退出 1）；annotated tag MUST 剥离链至提交；大写或混合大小写十六进制按 `mutable-ref` 候选解析（无同名 ref/tag 判 `revision-unresolvable`，`format` 拒绝为 `invalid-locator`）。可变 ref 在调用时对当前仓库状态解析一次、归一化为完整提交 ID 写入结果且返回后不再改变；**冻结载体只允许完整提交 ID**，可变 ref/缩写提交 MUST NOT 持久化为冻结锚点。浅克隆/部分克隆缺失 commit/tree/blob 对象 MUST 判 `object-missing`（退出 1），引擎 MUST NOT fetch、访问网络或自动解析缺失对象。

**对象类型与路径目标(object types and path targets)**：时间组件 MUST 解析为提交对象；路径目标 MUST 解析为该提交树中的常规文件 blob，模式封闭为 `100644` 或 `100755`。路径指向树（`040000`）、符号链接（`120000`）或 gitlink 子模块（`160000`）MUST 判 `not-a-file`（退出 1）；路径在该提交树不存在（不跟随重命名、不做大小写或 Unicode 归一化、精确树匹配）MUST 判 `path-absent`（退出 1）；空文件、二进制与非 UTF-8 文件仍是可解析的文件条目（返回 blob 对象 ID，不做文本解码或内容解析）。文件条目的解析 MUST 只定位文件本身，不存在 anchor、selector 或内容标识(content identity)维度。

**工作区观察(workspace_observation)**：封闭四值为 `not-applicable` / `clean` / `dirty` / `absent`。`not-applicable` = 输入为不可变提交（完整或缩写），或输入为可变 ref 但解析提交不等于当前 `HEAD`，或上下文为 bare 仓库（无工作树）。仅当输入类别为 `mutable-ref`、解析提交等于当前 `HEAD` 且上下文有工作树时计算：`absent` = 工作树中该路径无目录项；`clean` = 工作树该路径为常规文件、字节内容等于解析 blob 字节、且索引以同一 blob 对象 ID 跟踪；`dirty` = 其余情形（内容字节不同、索引对象不同或未跟踪、已暂存改动、工作树路径非普通文件等）。观察 MUST 只读（nofollow `lstat`、字节比较与只读索引查询）且不刷新索引或写入状态；观察永不改变解析结果，解析 MUST NOT 读取工作树或索引内容作为来源。

**显式仓库上下文与只读边界(explicit repository context and read-only boundary)**：仓库上下文 MUST 只由显式 `--repo PATH` 提供（`resolve`/`check` 必填），MUST NOT 从引擎自身路径或 `.specify/` 祖先搜索自定位。上下文不存在、非目录、非 Git 仓库或工作树子目录（非根）MUST 判 `not-a-git-repo`（结果信封，退出 2）；仓库、索引或对象存储不可读 MUST 判 `unreadable`（结果信封，退出 2）。嵌套 worktree MUST 解析为其自身的 gitdir/HEAD/对象库；bare 仓库可作解析上下文（`workspace_observation` 恒为 `not-applicable`）。只读 Git 对象查询 MUST 使用 argv 数组与固定只读环境（无 shell 插值），MUST NOT 写工作树、索引、refs 或对象库，也不得访问网络或 fetch。

## Resolution and Validation Semantics(解析与校验语义)

**封闭四动作(closed four actions)**：只读确定性引擎的动作封闭为 `parse` / `format` / `resolve` / `check`，无第五动作、无子命令、无第二引擎。`parse` 是纯词法解析——接受单条文本定位符 `file://<filepath>@<hash>`，返回 `filepath`、`hash`、`input_category` 与原 `locator`，MUST NOT 访问仓库，也 MUST NOT 判定 ref/对象是否存在或可解析，MUST NOT 归一化；合法退出 0，语法与路径安全失败落 `invalid-locator`/`unsafe-path`（退出 1）。`format` 是规范形态序列化器——只接受规范结构化值 `{filepath, hash}`（`hash` 为完整小写 40/64 位提交 ID，`filepath` 合法且零转义），输出 `file://<filepath>@<hash>` 规范文本；对非规范时间组件与 selector 形态记 `invalid-locator`、对非法路径记 `unsafe-path`（退出 1），MUST NOT 访问仓库，畸形结构化输入按输入错误退出 2。`resolve` 接受单条定位符（文本 `--locator` 或结构化 `--structured` 恰选其一）加显式 `--repo`，只经目标仓库 Git 对象库归一化为完整小写提交对象 ID，成功输出 `resolved` 与 `commit` / `input_category` / `filepath` / `hash` / `blob` / `workspace_observation`（不含 anchor 或内容标识(content identity)维度）。`check` 接受一条或多条 `--locator` 加显式 `--repo`，按输入顺序逐项给出封闭结果并输出聚合摘要；全部 `resolved` 退出 0，至少一项定位符级失败退出 1。

**固定单条判定顺序与错误分区(fixed decision order and error partition)**：单条 `resolve`（及 `check` 的每一项）MUST 按固定顺序判定并在首个失败类别处停止：语法与路径安全 → 仓库上下文与时间解析（对象格式核对、缩写唯一性、annotated tag 剥离、归一化为完整提交 ID）→ 路径在提交树中的存在与对象类型（仅常规文件 blob 可继续）；环境错误（`not-a-git-repo`/`unreadable`）与用法/输入错误先于逐条判定发生，且不得输出部分逐项 `resolved`。结果类别封闭为 9 值：`resolved`、`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`object-missing`、`not-a-git-repo`、`unreadable`。任何非 `resolved` 类别 MUST 作为失败如实呈现，MUST NOT 伪造成功、静默降级为 `resolved` 或回退到工作树/HEAD/空值猜测；畸形结构化输入不输出结果类别，而以 stderr 诊断退出 2；`not-a-git-repo`/`unreadable` 以结果信封呈现并退出 2。错误消息文案模板与 JSON/text 输出 schema 归 `contracts/engine-interface.contract.md`（本页不复述文案细节）。

**退出码与批量语义(exit codes and batch semantics)**：退出码固定为 `0`（请求的全部操作成功）、`1`（至少一项定位符级失败：`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`object-missing`，含 `format` 定位符级拒绝）、`2`（用法/输入/环境错误：未声明选项、缺失或非法参数、畸形结构化输入、空输入集合、`not-a-git-repo`、`unreadable`、声明事实缺失/损坏/失配）；多值冲突优先级 MUST 为 `2 > 1 > 0`。空输入集合 MUST 退出 2 且不得输出任何 `resolved` 或「已定位」报告；退出 2 不得输出猜测的成功信封。批量 `check` 结果 MUST 按输入顺序稳定输出并携带 0-based `index` 与原始 `locator`；重复定位符各自获得独立结果、不去重、不改变判定；`summary` 计数与逐项结果一致（`total = results 长度`、`resolved + failed = total`）；任何按内容排序的清单 MUST 按 UTF-8 字节序稳定排序。

**只读确定性与声明事实三层启动校验(read-only determinism and three-layer declaration-fact startup validation)**：引擎 MUST 只读、离线、零写盘（含在 sibling import 之前设置 `sys.dont_write_bytecode = True`，不写文件/缓存/索引/锁/临时文件）、零网络、不 fetch、不修改任何 Git 状态（工作树、索引、refs、对象库）；只经只读 Git 对象查询（argv 数组、无 shell、固定只读环境）解析，MUST NOT 刷新索引或触发 lazy fetch。输出只由显式输入、引擎所属仓库的声明事实与目标仓库只读 Git 对象状态决定（含工作区观察所依据的只读观察），MUST NOT 依赖 mtime、当前时间、随机数、时区、区域设置、环境变量顺序、当前工作目录或文件系统遍历顺序；同一仓库状态与输入的双跑输出 MUST 逐字节一致（文本与 JSON），消息不含绝对路径/时间戳。每次动作执行前（`-h`/`--help`/`--version` 除外）引擎 MUST 经 `.specify/scripts/python/declaration_reader.py` 从引擎自身仓库加载并校验声明事实 `path-time-positioning`，执行三层启动校验(three-layer startup validation)：层 A1（CLI 用法/选项矩阵，协议接口契约，fact 加载前校验）——`--action {parse,format,resolve,check}` 合法选项域是协议接口固定常量，`_validate_matrix` 中硬编码的选项域元组允许且必须（输出 `invalid choice for --action: <value>`），不属层 B 的「第二份成员词表」；层 A2（schema/键集/类型与协议标量常量校验，fact 加载后）——顶层键集与 `statement` 精确 6 键、四成员集的非空字符串列表结构与 `canonical_form_tokens`/`exit_codes` 映射结构、协议标量常量 `scheme_prefix: "file://"` 与 `filepath_hash_separator: "@"` 以及退出码 `ok: 0`/`locator-failure: 1`/`input-error: 2`（协议标量常量校验允许且必须，不构成第二份闭集成员副本）；层 B（运行时发射/分类/派发词表）——四个封闭成员词表 `actions`/`time_input_categories`/`result_categories`/`workspace_observations` 的成员 MUST 仅来自该次读取结果并作为唯一发射/分类/派发词汇，引擎代码 MUST NOT 硬编码并行的运行时成员表，也 MUST NOT 对这些成员做集合/键集合相等断言 against 硬编码期望值（「无第二份硬编码值域副本」专指层 B；层 A1 选项域元组与层 A2 协议标量常量校验不受此限）。事实缺失、损坏或结构/键集失配 MUST 退出 2 且不输出结果，引擎 MUST NOT 静默默认或返回成功。错误文案模板、输出 schema、Script Interface Contract 四标签 help / 单行 `--version` 与未声明选项退出 2 的精确约定见 `contracts/engine-interface.contract.md`。

## Adjacent Concept Boundaries(相邻概念边界)

本章逐行划清本概念与相邻概念的边界，每行给出「概念 / 是否文件时空坐标 / 可判定判据 / 既有 owner 指针」。本表 MUST NOT 推翻既有 owner 的语义，也 MUST NOT 把既有活引用重定义为文件时空坐标；既有 owner 的语法、字段与语义保持原样，需要时只以指针抵达。

| 概念(concept) | 是否文件时空坐标(is file space-time coordinate) | 可判定判据(decidable criterion) | 既有 owner 指针(existing owner pointer) |
|---------------|-------------------------------------------------|---------------------------------|------------------------------------------|
| 普通文件路径 / Markdown 链接 / docs `Source:` pointer | 否（活路径引用） | 空间-only、无时间组件，指向当前 owner 或当前位置 | `docs/concepts/documentation-model.md` § Source Pointer Grammar；`.specify/shared/guidelines/one-source-of-truth.md` |
| `path#Heading` pinning locator 与 pin-audit | 否（空间-only 活定位符；文件内部标题定位） | 路径 + 标题锚点，无时间组件；pin-audit 只解析声明 | `.specify/shared/definitions/pinning-definitions.md` § 定位符；`.specify/scripts/python/pin-audit.py` |
| `path:line` | 否（空间-only 活引用；文件内部行定位） | 路径 + 行号，校验文件存在与行范围，无时间 | `.specify/shared/guidelines/checklist-methodology.md` § file-line |
| 内容锚点 / `[#<selector>]`（`line`/`heading`/`symbol`） | 否（已从本协议移除；selector 形态/旧形态输入判 `invalid-locator` 退出 1） | 不再属于本协议语法/模型；`#` 仅在 `<filepath>` 中作字面文件名字符；文件内部定位归相邻机制 | 本 owner（`File-Level Scope and Removed Dimensions(文件级范围与已移除维度)` 节）；`.specify/shared/definitions/pinning-definitions.md` |
| 技能引用（bare / slash / at / `skill:` / 路径） | 否 | 归一化到技能或命令面，不定位文件条目 | `.specify/shared/definitions/skill-reference-definitions.md` |
| 证据指针 / `evidenceRefs` | 否（可作时间敏感载体取值） | 仓库相对路径或不可逆哈希，无时间 | `.specify/skills/internal/collect-evidence/references/evidence-contract.md` |
| journal 指针 `persistent:<kind>:<target>[#<anchor>]` / `runtime:<kind>:<target>` 与 `commit:<sha>` | 否（单组件指针文法） | `persistent:commit:<sha>` 时间-only、路径指针空间-only；并列出现不等于组合定位符；journal 文法不变 | `.specify/shared/declarations/facts/journal-format.yaml`；`.specify/scripts/python/journal-utils.py` |
| `commit:<sha>` / `base..head` / `REVIEW_BASE` / `REVIEW_HEAD` | 否（时间-only 或区间） | 标识版本或区间，不指向具体文件条目；区间不接受为时间组件 | `.specify/skills/sdd-loop-driver/references/stage-prompts.md`；`.specify/shared/workflow/acceptance-hardening.md` |
| 依赖版本 pin（`pyproject.toml`） | 否 | 工具/依赖版本约束，非文件定位 | `pyproject.toml` |
| seal `pinned_commit` | 否（时间-only 字段） | 封装回执的提交身份，可作记录级时间上下文 | `.specify/scripts/python/seal-utils.py` |
| 状态脊 `stage_base_commit` / `spine_stage_base_commit` | 否（记录级时间字段） | 阶段基线提交 ID，可作上下文绑定 | `.specify/skills/sdd-loop-driver/references/state-awareness.md`；`.specify/skills/sdd-loop-driver/scripts/loop-state.py` |
| Anchor / Goal 定义 | 否（活撰写定义） | `.specify/anchoring/`、`.specify/goals/` 的活档案；引用为活路径 | `.specify/shared/definitions/anchor-definitions.md`；`.specify/shared/definitions/goal-definitions.md` |
| `git rev-parse` / `git show <rev>:<path>` / `git blame` | 否（既有 git 用法） | 既有查询操作，语义不变；引擎只复用同类只读对象查询 | git 本身；既有脚本如 `.specify/scripts/python/doc-consistency-check.py` |
| 内容标识 / 内容摘要（content identity / digest） | 否（已从本协议模型移除，非坐标组成） | 不构成定位，不进入坐标语法/往返/结果类别 | 本 owner（`File-Level Scope and Removed Dimensions(文件级范围与已移除维度)` 节） |

## Framework Surface Adoption Classification(框架面采用分类)

本章把活路径引用与时间冻结引用的判据映射到框架各面类，给出逐面类可判定的分类与 MUST / MAY / MUST NOT 义务；判据的完整语义与接受形态归本页 `Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)` 节，本章只作面类映射并指向各类既有 owner。本协议只定位**文件条目(file entry)**（定位文件本身，不定位文件内容）；文件内部的行/标题定位归相邻机制 `path:line` 与 `path#Heading` pinning（语义与格式不变），本协议不越界、不复制。既有指针文法与检验问句保持不变。

**固定判据顺序(fixed decision order)**：

① **活路径引用(live path reference)**：引用意在指向当前 owner / 当前定义 / 当前文件位置，并预期随文件演化继续指向当前文件 → 保持空间-only(spatial-only)，MUST NOT 被要求、自动改写或追溯冻结；
② **时间冻结引用(time-frozen reference)**：引用陈述某一 Git 版本下文件条目或其过去状态（dated 记录、评审 / 验证 / checkpoint / 状态脊 / seal / 历史等载体中的内容主张）→ MUST 组合文件条目路径与时间（自包含规范定位符，或同记录 / 同一明确限定小节内唯一显式不可变或已归一化提交上下文，或逐引用显式提交绑定）；
③ **混合载体(mixed carrier)**：同一载体同时包含当前态字段与 dated 内容主张时，按字段/行(field/line) 分别归类——当前态字段是活路径引用，dated 内容主张是时间冻结引用；
④ **拒绝隐式上下文(rejected implicit context)**：没有显式时间上下文而使用「当前 HEAD / 最新版本 / mtime」等措辞的写法 MUST NOT 被接受为文件时空坐标。

**检验问句(test question)**：若目标文件在后续提交发生变化，该陈述是否仍在陈述**旧内容(old content)**？是 → 时间冻结引用；否（应继续指向当前文件）→ 活路径引用。

下表逐行给出 14 个框架面类的分类、可判定判据、义务与既有 owner 指针：

| 面类(face class) | 分类(classification) | 可判定判据(decidable criterion) | 义务(MUST / MAY / MUST NOT) | 既有 owner 指针(existing owner pointer) |
|------------------|----------------------|----------------------------------|-----------------------------|------------------------------------------|
| `.specify/shared/definitions/`、`.specify/shared/guidelines/`、`.specify/shared/workflow/`、`.specify/shared/patterns/`、`.specify/shared/declarations/`、glossary、framework-map、instructions 的交叉引用 | 活路径引用(live path reference) | 指向当前 owner 或节锚，应随原文演化；无时间组件 | MUST 保持空间-only；MUST NOT 被要求冻结、自动改写或追溯加时间组件；仅在明确引用历史内容时 MAY 以时间冻结形态出现 | `.specify/shared/guidelines/one-source-of-truth.md`；本页 `Adjacent Concept Boundaries(相邻概念边界)` 节 |
| docs 链接与 `Source:` pointer grammar | 活路径引用(live path reference) | 路径 + 可选 `#anchor`，无时间组件，指向当前 owner；需要陈述历史内容时改用本机制 | MUST 保持无时间组件与既有 `Source:` pointer 文法；MUST NOT 重定义 `Source:` pointer 文法；MUST NOT 从既有 docs 链接自动推断时间 | `docs/concepts/documentation-model.md` § Source Pointer Grammar |
| `path#Heading` pinning locator 与 pin 声明 / pin-audit | 活路径引用（空间-only locator；文件内部标题定位） | 路径 + 标题锚点，无时间组件；pin-audit 只解析活载体；文件内部标题定位归相邻机制，不是文件时空坐标 | MUST 保持既有语法、语义与既有事实与 finding 集不变；MUST NOT 追加时间组件或作为文件时空坐标重写；不作为本坐标 | `.specify/shared/definitions/pinning-definitions.md` § 定位符；`.specify/scripts/python/pin-audit.py` |
| `path:line` 文件行引用 | 活路径引用（文件内部行定位） | 路径 + 行号，无时间组件；嵌在 dated 冻结记录中时由该记录上下文绑定；文件内部行定位归相邻机制，不是文件时空坐标 | MUST 保持既有校验与语义；MUST NOT 被本协议取代或重定义；作为冻结主张时 MUST 按本页 `Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)` 节绑定时间 | `.specify/shared/guidelines/checklist-methodology.md` § file-line |
| 技能引用（bare / slash / at / `skill:` / 路径） | 活路径 / 名称归一化引用(live reference) | 归一化到技能或命令面，不定位文件条目 | MUST 按既有语法归一化；MUST NOT 被视为文件时空坐标或改成冻结形态；MAY 作为普通路径出现在 dated 记录的上下文绑定中 | `.specify/shared/definitions/skill-reference-definitions.md` |
| 证据 `findings.json` / `evidenceRefs` 与 test-evidence dated 记录 | 混合载体(mixed)：合同字段为活指针；dated 证据的内容主张为时间冻结引用 | `evidenceRefs` 为仓库相对路径或不可逆哈希；记录对某提交下文件条目的断言属 dated record | 合同形状 MUST 不变；dated 证据声明某版本文件条目时 MUST 以自包含定位符或同记录显式提交上下文绑定；MUST NOT 回溯改写旧证据 | `.specify/skills/internal/collect-evidence/references/evidence-contract.md`；`.specify/scripts/python/evidence-utils.py` |
| journal 指针 `persistent:<kind>:<target>[#<anchor>]` / `runtime:<kind>:<target>` 与 `commit:<sha>` | 现有单组件指针文法不变；journal 为 dated 记录 | `persistent:commit:<sha>` 时间-only、路径指针空间-only；并列出现不等于组合定位符 | MUST 保持既有指针文法与封闭 `pointer_kinds`；journal 中的文件条目内容主张 MUST 以自包含定位符或该记录 / 条目显式提交上下文绑定；MUST NOT 重定义 journal 文法 | `.specify/shared/declarations/facts/journal-format.yaml`；`.specify/scripts/python/journal-utils.py` |
| 评审记录 `review.md`（`REVIEW_BASE` / `REVIEW_HEAD`）、验证记录 `verification.md`（`baseline_commit`）、checkpoint（`checkpoints/*.md`）、状态脊（`stage_base_commit` / `spine_stage_base_commit`）、seal 回执（`pinned_commit`） | 时间冻结引用(time-frozen reference)（dated 记录载体） | 对某一提交下文件条目或状态的主张；字段为记录级显式时间上下文 | MUST 使路径内容主张绑定到该记录唯一不可变或已归一化提交上下文，或使用自包含规范定位符；多提交（base+head）记录 MUST 逐路径绑定对应提交；MUST NOT 把可变 ref 或缩写提交写入冻结锚点；既有字段与格式 MUST 不变 | `.specify/skills/sdd-loop-driver/references/stage-prompts.md`；`.specify/skills/sdd-loop-driver/references/state-awareness.md`；`.specify/scripts/python/loop-state.py`；`.specify/scripts/python/seal-utils.py` |
| feature 注册表 / 详情、register 的 dated 记录与 Status Tracking 行 | 混合载体(mixed)：当前态字段活引用；dated 记录内容主张时间冻结引用 | 当前 Spec Path / 详情链接 / owner 指针是活引用；dated 行对过去文件条目的主张属 dated record | 当前态字段 MUST 保持活引用；新建或修改的 dated 内容主张 MUST 按本页 `Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)` 节绑定时间；MUST NOT 回溯改写既有 dated 行 | `.specify/features.md`；`.specify/features/<ID>.md`；`.specify/shared/workflow/feature-integration.md` |
| history / session / knowledge / memory 记录 | 时间冻结引用(time-frozen reference)（dated 记录） | 记录过往会话、知识或决策时对文件条目的引用 | 新建或修改的内容主张 MUST 使用自包含定位符或同记录显式提交上下文；布局与文法 MUST 不变；MUST NOT 回溯重写 | `.specify/history/`、`.specify/session/`、`.specify/knowledge/` |
| Anchor / Goal 定义（`.specify/anchoring/`、`.specify/goals/`） | 活路径引用(live path reference) | 活撰写定义，引用当前档案 | MUST 保持活路径引用；MUST NOT 被强制冻结；MAY 在 dated 记录中作为路径引用由记录上下文绑定 | `.specify/shared/definitions/anchor-definitions.md`；`.specify/shared/definitions/goal-definitions.md` |
| 依赖版本 pin（`pyproject.toml` 等） | 非文件时空坐标(non-file-space-time-coordinate)（版本约束） | 工具或依赖版本，不是文件条目定位 | MUST NOT 被当作文件时空坐标或要求时间组件；MAY 按既有依赖管理语义维护 | `pyproject.toml` |
| 提交与区间引用（`commit:<sha>`、`base..head`、`REVIEW_BASE` / `REVIEW_HEAD`） | 时间-only 身份或区间引用(temporal-only / interval) | 只标识提交或区间，不指向具体文件条目内容；不可变提交可作记录级上下文；区间不是单文件时间组件 | MUST 保留既有 diff / review 语义；区间 MUST NOT 作为本机制时间组件（`invalid-locator`）；MAY 作同记录上下文（`Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)` 节） | `.specify/skills/sdd-loop-driver/references/stage-prompts.md`；`.specify/shared/workflow/acceptance-hardening.md` |
| commands / templates / skills / agents 指令面 | 活指令文本(live instruction face) | 引用 owner 或路径应始终指向当前规范 | MUST 保持自身路径引用为活引用；写入或核验冻结引用的指令 MUST 以指针引用概念 owner `.specify/shared/definitions/path-time-positioning-definitions.md`（适用处引用引擎 `.specify/scripts/python/path-time-positioning.py` 的 `check`）；MUST NOT 复制 owner 判据或强制冻结活引用 | 模板 / 技能 / 代理指令各自的既有 owner；本页 `Compatibility, Migration and Non-Goals(兼容、迁移与非目标)` 节 |

**分类约束(constraints)**：本表 MUST NOT 与活路径 / 时间冻结判据矛盾，MUST NOT 要求冻结活路径引用，MUST NOT 禁止时间敏感面使用同记录上下文绑定形态，MUST NOT 重定义任何既有指针前缀或文法，也 MUST NOT 发明第二套指针文法；既有文法（`path`、`path#Heading`、`path:line`、`evidenceRefs`、`commit:<sha>`、`runtime:*`、`persistent:*`、`Source:` pointer、技能引用）保持原样，检验问句保持不变。新义务只适用于新建或修改的内容，不回溯回填。

## Compatibility, Migration and Non-Goals(兼容、迁移与非目标)

**既有载体与指针文法不变(compatibility)**：下列既有载体与指针文法 MUST 保持原义与既有格式，MUST NOT 被重定义、改写或复制为第二套文法：`verification.md` 的 `baseline_commit` 与 SC 行；`review.md` 的 `REVIEW_BASE` / `REVIEW_HEAD`；状态脊的 `stage_base_commit` / `spine_stage_base_commit`；seal 回执的 `pinned_commit`；journal 的 `persistent:` / `runtime:` 指针文法与封闭 `pointer_kinds`；证据 `findings.json` 与 `evidenceRefs` 合同；feature 注册表列结构；history / memory（含 session / knowledge）布局；docs 的 `Source:` pointer 文法；pinning 的 `path#Heading`；`path:line`；技能引用语法；以及 `base..head` 区间语义。既有活路径引用继续有效且保持空间-only，既有时间冻结载体按其记录级上下文继续有效。

**迁移范围(migration)**：本机制 MUST NOT 对既有 spec、docs、features、history、session、knowledge、evidence、journal 与 dated 记录做全仓重写或回溯回填(no repo-wide rewrite or backfill)；新义务只适用于新建或修改的内容；既有 `base..head` 区间语义与 review / acceptance 归属不变；模板与指令面更新后使未来输出自然合规，既有守卫断言 MUST NOT 被削弱。

**历史交付只读(historical delivery read-only)**：历史交付 `135-path-time-positioning` 及其规格、证据与状态只读保留，不清除、不回溯改写、不回退；其坐标协议定义由本页取代声明取代，历史交付记录本身保持原样。

**旧格式与 selector 拒绝理由(legacy format and selector rejection rationale)**：旧格式 `<40hex>:<path>`（含 `<commit-id>:<path>` 与带 `#line=`/`#heading=`/`#symbol=` 的旧坐标）以及任何 selector 形态输入（`#…` 出现在 `<hash>` 位置或坐标尾部、`[#<selector>]` 作为定位符组成部分）在文本定位符动作中 MUST 一律判 `invalid-locator`（退出 1）拒绝，MUST NOT 自动转换、兼容接受或降级。裁决理由：本能力于 2026-12-22 刚合入、尚无历史持久坐标需要兼容；明确拒绝旧格式与 selector 形态可避免两套格式(dual-format)并存造成混淆(confusion)，是「不易混淆、易用」的关键。

**非目标(non-goals)**：本机制 MUST NOT 引入第二套存储、注册表、数据库、常驻服务、调度器、队列、缓存、持久索引或账本、运行时平台或第三方依赖；MUST NOT 访问网络、自动 fetch、修改 Git 历史或 push；MUST NOT 新增 `/speckit.*` 命令或技能、守护进程或新的强制工作流门(forced gate)；MUST NOT 回溯重写既有记录或改变既有 owner 语义；MUST NOT 接受区间或相对 revision 表达式作为单文件时间组件；MUST NOT 跟随重命名历史；不做 `git blame` 语义；不做语言特定符号解析；MUST NOT 以 mtime 或「最新 HEAD」作时间定位；MUST NOT 强迫冻结活路径；内容哈希或内容标识 MUST NOT 替代时空坐标，也不从哈希反推路径或内容位置。

## Declarations and Engine Pointers(声明事实与引擎指针)

**语义 owner 指针(semantic owner pointer)**：本文件 `.specify/shared/definitions/path-time-positioning-definitions.md`（运行时镜像 `.specify/shared/definitions/path-time-positioning-definitions.md`）是「文件时空坐标(File Space-Time Coordinate)」的单一语义 owner(single semantic owner)；其他位置 MUST 只按路径或节锚引用本页，MUST NOT 提供第二定义点或复述本页的闭集、表格或判据。

**声明事实指针(declaration fact pointer)**：机器可读闭集由唯一最小声明事实 `.specify/shared/declarations/facts/path-time-positioning.yaml` 单一声明（运行时镜像 `.specify/shared/declarations/facts/path-time-positioning.yaml`），并由 `.specify/scripts/python/declaration_reader.py` 只读读取。各封闭值域的成员只在声明事实出现一次；本页与引擎不复述第二份成员清单，只以指针抵达。

**只读确定性引擎指针(read-only deterministic engine pointer)**：唯一引擎为 `.specify/scripts/python/path-time-positioning.py`（运行时镜像 `.specify/scripts/python/path-time-positioning.py`），是显式调用、只读、离线、确定性的解析与校验工具，动作封闭为四值且无第五动作、无子命令、无第二引擎；动作语义、输出 schema、错误模板与退出码归本页 `Resolution and Validation Semantics(解析与校验语义)` 节及声明事实拥有，代码不持有第二份对外闭集副本。

**事实三层启动校验(declaration fact three-layer startup validation)**：引擎在每次动作执行前（`-h` / `--help` / `--version` 除外）经 `.specify/scripts/python/declaration_reader.py` 从引擎所属仓库加载并校验声明事实 `path-time-positioning`，执行三层启动校验(three-layer startup validation)：层 A1（CLI 用法/选项矩阵——`--action {parse,format,resolve,check}` 合法选项域为协议接口固定常量，在 fact 加载前校验；允许且必须硬编码该协议固定选项域元组，不属第二份成员词表）；层 A2（顶层/statement 键集、类型/结构与协议标量常量校验，协议标量常量由协议接口固定，允许且必须校验）；层 B（四个成员词表 `actions`/`time_input_categories`/`result_categories`/`workspace_observations` 作为运行时发射/分类/派发词汇，其成员 MUST 仅来自该次读取结果并作为唯一发射词汇，引擎 MUST NOT 硬编码并行的运行时成员表，也不得对这些成员做集合/键集合相等断言 against 硬编码期望值；「无第二份硬编码值域副本」专指层 B）。事实缺失、损坏、结构不合、键集失配或协议标量常量失配 MUST 以退出 2 失败关闭且不输出结果，MUST NOT 静默默认或返回成功。

**镜像与复制指针(mirror and replication pointers)**：框架源改动先落 `.specify/shared/` 与 `.specify/scripts/`；运行时镜像由 `.specify/scripts/python/sync-mirrors.py` 生成且与本页、声明事实、引擎各自逐字节一致（`.specify/shared/definitions/path-time-positioning-definitions.md`、`.specify/shared/declarations/facts/path-time-positioning.yaml`、`.specify/scripts/python/path-time-positioning.py`），MUST NOT 手改镜像；分发与副本沿用既有生成器，不新增第二套投影机制。

**无第二机制成员(non-membership of any second mechanism)**：本概念的全部机制成员恰为语义 owner 本页、单一声明事实 `.specify/shared/declarations/facts/path-time-positioning.yaml`、单一引擎 `.specify/scripts/python/path-time-positioning.py` 与既有面的最小指针接线、登记与守卫；MUST NOT 存在第二套存储、注册表、数据库、服务、调度器、队列、缓存、持久索引、依赖、第二引擎或第二定义点。
