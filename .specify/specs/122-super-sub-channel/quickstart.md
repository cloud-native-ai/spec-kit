# Quickstart — 122-super-sub-channel

**Feature**: 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**Date**: 2026-12-09

本文件给出本特性的四个可判定场景：读者按场景走一遍，能得到「这次走哪条通道、为什么、证据在哪」的确定答案。

**读法约定**：本文件只给**已实测**的命令读数。凡标注「实现后形态」的条目是契约形态，不是当前可执行命令——本阶段不写实现代码，其读数由实现阶段经测试唯一入口采集后回填。

---

## 场景 1 — 一次派发走的是哪条通道、为什么

**问题**：维护者拿到一条已发生的派发记录，如何判定它走的是协议通道还是 stdio 通道，依据是什么。

**读法**：读该派发的**既有载体记录**（`data-model.md` E-3 的落点表），取三个字段：

| 字段 | 期望 |
|------|------|
| `channel` | `protocol` 或 `stdio`，非空 |
| `channel_reason` | 封闭四值之一，非空 |
| `capability_probe_ref` | 指向一条可解析的探测记录 |

**判据**：`channel = protocol` 当且仅当 `channel_preference = auto` 且 `capability_reading = supported`；其余每一格都落到 `stdio` 且 `channel_reason` 非空。不存在「`stdio` 且理由缺失」的记录。

**本机实测读数**（2026-12-09）：`qodercli` 1.1.108 **确实**暴露一个 ACP v1 服务端面，但它的规范传输是 stdio，采用它会替换完成判定路径，因此读数不是「未声明协议面」而是**具名的载体不可采纳**：

```text
$ command -v qodercli
/home/agent/.local/bin/qodercli

$ qodercli --version
1.1.108
```

本线此后产生的每一条派发记录，其读数都会是：

| 字段 | 值 |
|------|-----|
| `matched_protocol` | `acp` |
| `carrier_shape` | `stdio-protocol` |
| `capability_reading` | `unsupported` |
| `capability_reason` | `transport-conflicts-completion-path` |
| `channel` | `stdio` |
| `channel_reason` | `capability-unsupported` |

这是**具名降级**，不是失败：读者能分辨「因为不支持而回退」与「因为出错而失败」，也能分辨「没有协议面」与「有协议面但载体不可采纳」。完整实测读数见 `research.md` § 本机实测。

---

## 场景 2 — 派发前的能力探测：确定性、零副作用

**问题**：父方如何在派发之前确定子代理是否支持协议通道，且探测本身不留痕迹。

**读法**：探测读数的语义、阶梯与失败读法归 `shared/definitions/superagent-definitions.md` 的 `## Communication Channel (通信通道)` 一节与 `contracts/channel-owner.contract.md` C-009 的两张封闭表；可执行形态是 `scripts/python/channel-probe.py`（**实现后形态**，本阶段不存在）。

**探测做什么**：对解析到的可执行文件做一次**确定性静态标记扫描**——按 C-009 表一的合取标记集逐条匹配文件字节。**不执行目标 CLI、不启动其任何子命令、不绑定端口、不打开监听套接字、不启动协议端点、不建立任何会话、不写盘。**

**判据**（三条同时成立）：

1. 同一 CLI 与同一输入连续探测 ≥3 次，输出与退出码逐字节相同。
2. 探测前后工作树读数不变（无新增或改动文件）。
3. 探测不启动任何进程、不绑定端口、不作为服务端接受连接。

**当前实测读数**（2026-12-09，本机；证明该判据在真实 CLI 上可达成）：

```text
$ B=/home/agent/.qoder/bin/qodercli/qodercli-1.1.108
$ for i in 1 2 3; do grep -a -o -F -e 'session/prompt' -e 'session/new' -e 'agentCapabilities' -e 'authMethods' -e '--acp' "$B" | sort | sha256sum; done
4719e457a9cbf7062f16d868082f228429aeceb689acca5b7b228d1bc9068191  -
4719e457a9cbf7062f16d868082f228429aeceb689acca5b7b228d1bc9068191  -
4719e457a9cbf7062f16d868082f228429aeceb689acca5b7b228d1bc9068191  -
```

三次扫描读数逐字节相同。标记命中读数（`session/prompt` 2、`session/new` 4、`agentCapabilities` 3、`authMethods` 3、`--acp` 3）与 A2A 标记集零命中读数见 `research.md` § 本机实测。

---

## 场景 3 — 协议优先，回退是可判定的降级

**问题**：支持则走协议、不支持则回退——回退如何与「出错」区分。

**读法**：走 `contracts/channel-selection.contract.md` C-038 的六格夹具矩阵（3 读数 × 2 派发声明），逐格断言选中通道与理由。

| `channel_preference` | `capability_reading` | `channel` | `channel_reason` |
|---|---|---|---|
| `auto` | `supported` | `protocol` | `capability-supported` |
| `auto` | `unsupported` | `stdio` | `capability-unsupported` |
| `auto` | `undetermined` | `stdio` | `capability-undetermined-conservative` |
| `stdio-only` | `supported` | `stdio` | `declared-stdio-only` |
| `stdio-only` | `unsupported` | `stdio` | `declared-stdio-only` |
| `stdio-only` | `undetermined` | `stdio` | `declared-stdio-only` |

**判据**：六格逐格一致且理由非空；`undetermined` 永不产生 `protocol`，且不阻塞派发。

**注意**：`undetermined` 与 `unsupported` 都回退，但**理由不同**——前者是「探测没读出来，按保守处理」，后者是「读出来了，不支持」。`unsupported` 内部还按 `capability_reason` 细分（无协议面 / 载体与完成判定路径冲突 / 需要端口），读者据此能定位到具体原因。

---

## 场景 4 — 两条通道下同一套判定与结算

**问题**：换通道会不会换掉完成判定或结算语义。

**读法**：完成判定路径（完成哨兵字面量 + 「最后非空行」判定 + 退出记录）与通道无关，两条通道下同样在场且零改动；结算值域、每值正证据、反应与违例种类仍由 `shared/definitions/superagent-definitions.md` § Termination 与 `scripts/python/role-edge-check.py` 拥有。

**判据**：

1. 同一夹具在两条通道下各执行一次结算，结算值与所需正证据类型逐值一致。
2. 判定引擎的动作集、退出码与违例种类集合零新增。
3. 哨兵字面量、watcher 判定表与退出码集合、阶段 deadline、确认门的变更前后 diff 为空。

**当前实测读数**（2026-12-09，本机；本线类别解析）：

```text
$ python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:122-super-sub-channel"
unit_id: spec:122-super-sub-channel
flow_class: execution
flow_type: -
source: declaration
marker: null
basis: null
neutral: false
```

本线为 `execution` 类，因此 plan 阶段按执行类门禁集校验；表达类的四项校验不适用。

---

## 本阶段不做

- 不写实现代码、不写测试（implement 阶段）。
- 不落 `tasks.md`（tasks 阶段）。
- 不改 `requirements.md` 的 FR/SC 语义。
- 不 push。
