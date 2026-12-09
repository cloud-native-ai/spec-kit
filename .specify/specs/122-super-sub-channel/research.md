# Research — 122-super-sub-channel

**Feature**: 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**Date**: 2026-12-09 | **Access date for every external fact below**: 2026-12-09
**Input**: `.specify/specs/122-super-sub-channel/requirements.md`（35 FR / 13 SC）§ 调研问题 七条
**调研方法 owner**: 既有 study-online / research 技能（`shared/` 下相应技能定义）；本文件只承载事实、实测读数与映射分析，不拥有判据。

## 0. 本文件的证据形态

本节的规则不自有：证据形态、问题承接、冲突处理与形态边界的义务归 `contracts/research.contract.md` 的 C-071…C-079（本文件按指针引用，不复制其条款）。下面只写本文件的**执行形态**。

- 每条**外部**事实带三元组：`[source: <URL> | published/updated: <日期或「来源未标注日期」> | accessed: 2026-12-09]`（C-072）。
- 每条**本机实测**事实带可复算命令与读数，见 § 本机实测（C-077）。
- 来源冲突**如实记录两侧原文与各自 URL**，不做调和式改写，见 § 冲突（C-076）。
- 本文件按路径引用 `shared/definitions/superagent-definitions.md` 的下行角色字段块、上行回传要素、消息类封闭集、结算值域与 § Carrier Evidence 封闭表；**不复制这些表，也不复述其成员或计数**（C-074）。
- 抓取失败的 URL 记录在 § 来源清单 的「抓取失败」段，**不作为证据使用**；仅出现在搜索结果摘要中、未实际抓取的页面明确标注（C-072）。

---

## Q1 — A2A 与 ACP 各自的传输层、消息模型、能力发现 / agent card、任务生命周期、流式与取消、鉴权、与 MCP 的关系、成熟度与治理状态

### Q1.a — A2A（Agent2Agent）

**传输层**

- v1.0 的 JSON-RPC 绑定要求：「**Protocol:** JSON-RPC 2.0 over HTTP(S)」；「**Content-Type:** `application/json` for requests and responses」；「**Method Naming:** PascalCase method names matching gRPC conventions (e.g., `SendMessage`, `GetTask`)」；「**Streaming:** Server-Sent Events (`text/event-stream`)」。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期（页面标 Latest Released Version 1.0.0） | accessed: 2026-12-09]
- 规范分三层：canonical data model（Protocol Buffers）、abstract operations、protocol bindings（JSON-RPC、gRPC、HTTP/REST、custom）；`spec/a2a.proto` 是「the single authoritative normative definition of all protocol data objects and request/response messages」。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v1.0 同时定义 gRPC 绑定与 HTTP+JSON/REST 绑定；`AgentInterface.protocolBinding` 的「core ones officially supported are `JSONRPC`, `GRPC` and `HTTP+JSON`」。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v0.3.0 表述：「A2A supports multiple transport protocols, all operating over **HTTP(S)**」；「A2A communication **MUST** occur over **HTTP(S)**」；「Agents **MUST** implement at least one of the three core transport protocols defined in this specification.」 [source: https://a2a-protocol.org/v0.3.0/specification/ | published/updated: 来源未标注日期（页面标 Latest Version 0.3.0） | accessed: 2026-12-09]
- 指导原则：「**Simple:** Reuse existing, well-understood standards (HTTP, JSON-RPC 2.0, Server-Sent Events).」 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**消息模型**

- v1.0 `Task` 字段：`id`（必填，服务端生成）、`contextId`（可选）、`status`（TaskStatus，必填）、`artifacts`（可选数组）、`history`（Message 数组，可选）、`metadata`（可选）。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v1.0 `Message` 字段：`messageId`（必填）、`contextId`（可选）、`taskId`（可选）、`role`（必填）、`parts`（必填数组）、`metadata`、`extensions`、`referenceTaskIds`。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v1.0 `Role` 取值：`ROLE_UNSPECIFIED`、`ROLE_USER`（「The message is from the client to the server.」）、`ROLE_AGENT`（「The message is from the server to the client.」）。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v1.0 `Part` 是 one-of：`text` / `raw` / `url` / `data`，「A `Part` MUST contain exactly one of the following」；另有可选 `metadata`、`filename`、`mediaType`。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v1.0 `Artifact` 字段：`artifactId`（必填，task 内唯一）、`name`、`description`、`parts`（必填，至少一个 part）、`metadata`、`extensions`。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 语义：「Messages SHOULD NOT be used to deliver task outputs. Results SHOULD BE returned using Artifacts associated with a Task.」 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**能力发现 / Agent Card**

- 「A2A Servers **MUST** make an Agent Card available.」发现机制三选：well-known URI、registries/catalogs、direct configuration。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- IANA well-known URI（v1.0 §14.3）：「**URI suffix:** agent-card.json」；「The `.well-known/agent-card.json` URI provides a standardized location for discovering an A2A agent's capabilities, supported protocols, authentication requirements, and available skills.」 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v1.0 `AgentCard` 字段含 `supportedInterfaces`（必填，「Ordered list of supported interfaces. The first entry is preferred.」）、`capabilities`、`securitySchemes`、`securityRequirements`、`defaultInputModes`、`defaultOutputModes`、`skills`、`signatures` 等。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v1.0 `AgentCapabilities` 字段：`streaming`、`pushNotifications`、`extensions`、`extendedAgentCard`。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v1.0 `AgentInterface` 字段：`url`（必填）、`protocolBinding`（必填）、`tenant`（可选）、`protocolVersion`（必填，「Examples: "0.3", "1.0"」）。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- Agent Card 可签名：「Agent Cards **MAY** be digitally signed using JSON Web Signature (JWS) as defined in RFC 7515」；规范化「MUST」用 RFC 8785（JCS）。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**任务生命周期**

- v1.0 `TaskState` 枚举：`TASK_STATE_UNSPECIFIED`、`TASK_STATE_SUBMITTED`、`TASK_STATE_WORKING`、`TASK_STATE_COMPLETED`（terminal）、`TASK_STATE_FAILED`（terminal）、`TASK_STATE_CANCELED`（terminal）、`TASK_STATE_INPUT_REQUIRED`（interrupted）、`TASK_STATE_REJECTED`（terminal）、`TASK_STATE_AUTH_REQUIRED`（interrupted）。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 终态集：`TASK_STATE_COMPLETED`、`TASK_STATE_FAILED`、`TASK_STATE_CANCELED`、`TASK_STATE_REJECTED`；向终态 Task 发消息会得到 `UnsupportedOperationError`。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 流关闭规则：「The stream MUST close when the task reaches a terminal state」。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 任务内鉴权：agent「MUST transition the TaskState to `TASK_STATE_AUTH_REQUIRED`」，并「MUST include a TaskStatus message explaining the required authorization」。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v0.3.0 JSON-RPC `TaskState` 取值（小写连字符）：`submitted`、`working`、`input-required`、`completed`、`canceled`、`failed`、`rejected`、`auth-required`、`unknown`。 [source: https://a2a-protocol.org/v0.3.0/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**流式与取消**

- v1.0 JSON-RPC 核心方法：`SendMessage`、`SendStreamingMessage`、`GetTask`、`ListTasks`、`CancelTask`、`SubscribeToTask`，以及 push-notification config 系列与 `GetExtendedAgentCard`。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 流式：`SendStreamingMessage` —「Sends a message and subscribes to real-time updates via Server-Sent Events.」；「**Response:** HTTP 200 with `Content-Type: text/event-stream`」；每条 SSE `data:` 行是一个包着 `StreamResponse` 的 JSON-RPC result。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 流事件对象：`TaskStatusUpdateEvent` 与 `TaskArtifactUpdateEvent`。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 取消：`CancelTask` —「Cancels an ongoing task.」；对已在终态的 task 取消会得到 `TaskNotCancelableError`。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 推送通知（流式替代）：「Asynchronous task updates delivered via server-initiated HTTP POST requests to a client-provided webhook URL」。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**鉴权**

- v1.0 `SecurityScheme` 是「a discriminated union type based on the OpenAPI 3.2 Security Scheme Object」，且 MUST 恰好含 `apiKeySecurityScheme` / `httpAuthSecurityScheme` / `oauth2SecurityScheme` / `openIdConnectSecurityScheme` / `mtlsSecurityScheme` 之一。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 客户端鉴权流程三步：经 AgentCard 的 `securitySchemes` 发现要求 → 带外取得凭证 → 每次 A2A 请求在协议适配的 header 或 metadata 中携带。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 传输安全：「Production deployments **MUST** use encrypted communication (HTTPS for HTTP-based bindings, TLS for gRPC)」；「TLS 1.3+ recommended」。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**与 MCP 的关系**

- v1.0 Appendix B 原文：「A2A and MCP are complementary protocols designed for different aspects of agentic systems」；MCP「Focuses on standardizing how AI models and agents connect to and interact with **tools, APIs, data sources, and other external resources.**」；A2A「Focuses on standardizing how independent, often opaque, **AI agents communicate and collaborate with each other as peers.**」 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v1.0 发布文：「MCP is commonly used for tool and context integration at the individual agent level. A2A focuses on communication and coordination between agents. In practice, many systems will use both: MCP inside agents, A2A between agents.」 [source: https://a2a-protocol.org/latest/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/ | published/updated: 2026-03-12 | accessed: 2026-12-09]
- AAIF 公告：「While the Model Context Protocol (MCP) serves as the vertical integration layer connecting agents to internal tools and databases, A2A acts as the horizontal protocol enabling peer-to-peer collaboration.」 [source: https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ | published/updated: 2026-08-27 | accessed: 2026-12-09]

**成熟度与治理**

- 当前版本：「**Latest Released Version** `1.0.0`」，previous versions `0.3.0`、`0.2.6`、`0.1.0`。 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- v1.0 定位：「the release of A2A Protocol v1.0, marking the first stable, production-ready version of the open standard for communication between AI agents.」 [source: https://a2a-protocol.org/latest/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/ | published/updated: 2026-03-12 | accessed: 2026-12-09]
- TSC 成员：「The A2A Technical Steering Committee includes representatives from AWS, Cisco, Google, IBM Research, Microsoft, Salesforce, SAP, and ServiceNow.」 [source: https://a2a-protocol.org/latest/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/ | published/updated: 2026-03-12 | accessed: 2026-12-09]
- 起源与 Linux Foundation 捐赠：「an open protocol created by Google for secure agent-to-agent communication and collaboration」；「a collaborative effort launched by Google in April and with growing support from more than 100 leading technology companies.」 [source: https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents | published/updated: 2025-06-23 | accessed: 2026-12-09]
- 当前治理归属：「The Agent2Agent (A2A) protocol has officially been accepted as a Growth Stage project at the Agentic AI Foundation (AAIF).」 [source: https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ | published/updated: 2026-08-27 | accessed: 2026-12-09]
- 许可：站点页脚「Copyright 2026 The Linux Foundation. Licensed under the Apache License 2.0.」 [source: https://a2a-protocol.org/latest/specification/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 迁移姿态：v1.0「tightens specification behavior, which includes breaking changes in the interaction protocol. AgentCard, however, has evolved in a backward-compatible way」。 [source: https://a2a-protocol.org/latest/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/ | published/updated: 2026-03-12 | accessed: 2026-12-09]

### Q1.b — ACP（Agent Client Protocol，Zed / JetBrains）

**传输层**

- 「ACP uses JSON-RPC to encode messages. JSON-RPC messages **MUST** be UTF-8 encoded.」「The protocol currently defines one transport mechanism for agent-client communication: stdio」「Agents and clients **SHOULD** support stdio whenever possible.」 [source: https://agentclientprotocol.com/protocol/v1/transports | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- stdio 规则：「The client launches the agent as a subprocess.」；「Messages are delimited by newlines (`\n`), and **MUST NOT** contain embedded newlines.」；「The agent **MUST NOT** write anything to its `stdout` that is not a valid ACP message.」；stderr 可承载 UTF-8 日志。 [source: https://agentclientprotocol.com/protocol/v1/transports | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 自定义传输：「Agents and clients **MAY** implement additional custom transport mechanisms … The protocol is transport-agnostic」；「A remote transport based on Streamable HTTP is being specified in the transport RFD」。 [source: https://agentclientprotocol.com/protocol/v1/transports | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 「The protocol follows the JSON-RPC 2.0 specification with two types of messages: Methods are request-response pairs that expect a result or error. Notifications are one-way messages that don't expect a response.」 [source: https://agentclientprotocol.com/protocol/v1/overview | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**消息模型**

- Agent 基线方法：`initialize`、`authenticate`、`session/new`、`session/prompt`；可选 `session/load`、`logout`、`auth/status`、`session/set_mode`；通知 `session/cancel`。 [source: https://agentclientprotocol.com/protocol/v1/overview | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- Client 基线方法 `session/request_permission`；可选 `fs/read_text_file`、`fs/write_text_file`、`terminal/*`、`elicitation/create`；通知 `elicitation/complete`、`auth/status_update`、`session/update`。 [source: https://agentclientprotocol.com/protocol/v1/overview | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- `session/update` 变体（`sessionUpdate` 判别器）：`user_message_chunk`、`agent_message_chunk`、`agent_thought_chunk`、`subagent_update`、`session_message`、`session_message_chunk`、`tool_call`、`tool_call_update`、`plan`、`plan_update`、`plan_removed`、`available_commands_update`、`current_mode_update`、`config_option_update`、`session_info_update`、`usage_update`、`notice`、`compaction_update`、`compaction_summary_chunk`。 [source: https://agentclientprotocol.com/protocol/v1/prompt-turn | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 内容块：`text`、`image`、`audio`、`resource`、`resource_link`；「ACP's `ContentBlock` is compatible with, and a superset of, the Model Context Protocol (MCP) 2025-06-18 `ContentBlock`」。 [source: https://agentclientprotocol.com/protocol/v1/content | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 工具调用模型：`tool_call` / `tool_call_update` 携带 `toolCallId`（必填）、`title`（必填）、`name`、`kind`、`status`、`content`、`locations`、`rawInput`、`rawOutput`；工具种类含 `read`、`edit`、`delete`、`move`、`search`、`execute`、`think`、`fetch`、`switch_mode`、`other`；状态为 `pending`、`in_progress`、`completed`、`failed`。 [source: https://agentclientprotocol.com/protocol/v1/tool-calls | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 路径约定：「All file paths in the protocol **MUST** be absolute.」；行号 1-based；JSON 键 `camelCase`，判别器字符串 `snake_case`。 [source: https://agentclientprotocol.com/protocol/v1/overview | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**能力发现 / 版本协商**

- 「Before a Session can be created, Clients **MUST** initialize the connection by calling the `initialize` method with: The latest protocol version supported; The capabilities supported.」 [source: https://agentclientprotocol.com/protocol/v1/initialization | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 版本号语义：「a single integer that identifies a **MAJOR** protocol version. This version is only incremented when breaking changes are introduced.」示例 `"protocolVersion": 1`。 [source: https://agentclientprotocol.com/protocol/v1/initialization | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 协商：Agent 支持则 MUST 回同版本，否则 MUST 回它支持的最新版本；Client 不支持 Agent 给出的版本时「SHOULD close the connection and inform the user about it」。 [source: https://agentclientprotocol.com/protocol/v1/initialization | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 能力是可选且增量：「Clients and Agents **MUST** treat all capabilities omitted in the `initialize` request as **UNSUPPORTED**.」 [source: https://agentclientprotocol.com/protocol/v1/initialization | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- Agent 能力：`loadSession`、`promptCapabilities`（`image`、`audio`、`embeddedContext`）、`mcpCapabilities`（`http`、`sse`）、`sessionCapabilities`（`list`、`delete`、`additionalDirectories`、`systemPrompt`、`resume`、`close`）、`auth`（`logout`、`status`）。 [source: https://agentclientprotocol.com/protocol/v1/initialization | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**会话 / 任务生命周期**

- 基线：「As a baseline, all Agents **MUST** support `session/new`, `session/prompt`, `session/cancel`, and `session/update`.」 [source: https://agentclientprotocol.com/protocol/v1/initialization | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- `session/prompt` 响应的 stop reason：`end_turn`、`max_tokens`、`max_turn_requests`、`refusal`、`cancelled`。 [source: https://agentclientprotocol.com/protocol/v1/prompt-turn | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**流式与取消**

- 流式是通知式的（不是 SSE）：agent 经 `session/update` 通知流式推送（`agent_message_chunk`、`agent_thought_chunk`、`tool_call_update` 等）；同 `messageId` 的 chunk 属同一条消息。 [source: https://agentclientprotocol.com/protocol/v1/prompt-turn | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 回合取消：「Clients **MAY** cancel an ongoing prompt turn at any time by sending a `session/cancel` notification」；Agent「MUST respond to the original `session/prompt` request with the `cancelled` stop reason」。 [source: https://agentclientprotocol.com/protocol/v1/prompt-turn | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 通用请求取消：`$/cancel_request` 通知；被取消的请求「MUST send one of these responses for the original request: A valid response with appropriate data … An error response with code `-32800` (Request Cancelled)」；取消「remains optional」。 [source: https://agentclientprotocol.com/protocol/v1/cancellation | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**鉴权**

- 「ACP authentication is negotiated during initialization. Agents advertise available authentication methods in `authMethods`.」 [source: https://agentclientprotocol.com/protocol/v1/authentication | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 两种方法类型：默认 `agent`（协议驱动，Client 调 `authenticate` 带 `methodId`）与 `terminal`（Client 交互式拉起配置的 agent 程序后重连并重新 initialize；需要 `clientCapabilities.auth.terminal`；「Clients **MUST NOT** pass a `terminal` method」给 `authenticate`）。 [source: https://agentclientprotocol.com/protocol/v1/authentication | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 鉴权状态：`authenticated`、`unauthenticated`、`not_required`、`unknown`；鉴权必需错误码 `-32000`。 [source: https://agentclientprotocol.com/protocol/v1/authentication | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**与 MCP 的关系**

- 「The Model Context Protocol (MCP) connects an Agent to tools, resources, and prompts. ACP connects a Client to that Agent. You don't choose between them. Most ACP Agents are also MCP clients.」 [source: https://agentclientprotocol.com/get-started/related-protocols | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 与 A2A 的分工（ACP 官方表述）：「Use ACP when a program drives an Agent and stays involved during each turn. Use A2A when an agent hands a task to another agent, often one run by a different party, and that agent handles it on its own.」 [source: https://agentclientprotocol.com/get-started/related-protocols | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 与 LSP 的关系：「ACP follows LSP's structure. Both use JSON-RPC 2.0, the editor usually starts the server as a subprocess and talks to it over stdio, and both sides negotiate capabilities during initialization.」 [source: https://agentclientprotocol.com/get-started/related-protocols | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**成熟度与治理**

- 治理：「ACP is jointly governed by Zed and JetBrains … while working toward transitioning to an independent foundation.」Lead maintainers：「Ben Brandt (Zed Industries) and Sergey Ignatov (JetBrains)」。 [source: https://agentclientprotocol.com/community/governance | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 许可：「All repositories in the ACP organization should be licensed under the Apache 2.0 License.」 [source: https://agentclientprotocol.com/community/governance | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 当前版本：v1（`protocolVersion: 1`）是稳定面；v2 进入 Preview：「**Published:** November 20, 2026 … Today **v2 moves to Preview**.」「v2 is a Preview. … it is not frozen.」「Adding v2 support still should not mean dropping v1.」 [source: https://agentclientprotocol.com/announcements/acp-v2-preview | published/updated: 2026-11-20 | accessed: 2026-12-09]
- v2 线级变化：「JSON-RPC batches are gone, as in MCP. A request ID is a string or an integer, never `null`.」；新错误 `-32022`；远程传输与 prompt steering/queueing **不在**本次 Preview 内。 [source: https://agentclientprotocol.com/announcements/acp-v2-preview | published/updated: 2026-11-20 | accessed: 2026-12-09]
- 起源：Zed 博文「Bring Your Own Agent to Zed — Introducing the Agent Client Protocol (ACP) with Google's Gemini CLI as our first integration」，日期 2025-08-27；JetBrains × Zed 协作公告 2025-10-06。 [source: https://zed.dev/acp | published/updated: 来源未标注日期（页面列出 2025-08-27 … 2025-10-16 的带日期博文） | accessed: 2026-12-09]

### Q1.c — ACP（Agent Communication Protocol，IBM / BeeAI）——同名不同物

- 传输：「ACP is lightweight, HTTP-native」；「**REST-Based Design**: ACP is built on REST principles, exposing well-defined HTTP endpoints for sending, receiving, and routing agent messages.」；「**SDK-Optional Architecture**: ACP can be used directly via HTTP clients like curl or Postman」。 [source: https://research.ibm.com/projects/agent-communication-protocol | published/updated: 来源未标注日期（页面列出 2025-03-14 … 2025-06-13 的资源） | accessed: 2026-12-09]
- 规范载体是 OpenAPI 文档：「**OpenAPI Specification**. Defines the REST API endpoints, request/response formats, and data models to form the ACP protocol.」 [source: https://github.com/i-am-bee/acp | published/updated: 仓库于 2025-08-27 归档 | accessed: 2026-12-09]
- 核心概念：Agent Manifest、Run、Message、MessagePart、Await、Sessions。 [source: https://github.com/i-am-bee/acp | published/updated: 仓库于 2025-08-27 归档 | accessed: 2026-12-09]
- Run 状态：`created`、`in-progress`、`awaiting`、`completed`、`cancelling`、`cancelled`、`failed`。 [source: https://agentcommunicationprotocol.dev/core-concepts/agent-run-lifecycle | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 端点：`POST /runs`（`mode` ∈ `sync` | `async` | `stream`）、`GET /runs/{run_id}`、`POST /runs/{run_id}`（resume awaiting）、`POST /runs/{run_id}/cancel`（返回 `202 Accepted`）。 [source: https://agentcommunicationprotocol.dev/core-concepts/agent-run-lifecycle | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 流式：「ACP handles streaming using Server-Sent Events (SSE) over HTTP.」 [source: https://research.ibm.com/projects/agent-communication-protocol | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 取消是两段式：`cancelling` → agent 确认后进入终态 `cancelled`。 [source: https://agentcommunicationprotocol.dev/core-concepts/agent-run-lifecycle | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 鉴权：**未找到权威证据**（检索「Agent Communication Protocol authentication security scheme」；已抓取的 IBM Research 页、仓库 README 与 run-lifecycle 页均未描述鉴权方案）。证据边界 = § 来源清单 的条目 20–23（`lfaidata.foundation` 博文 / `github.com/i-am-bee/acp` / `research.ibm.com` 项目页 / `agentcommunicationprotocol.dev` run-lifecycle 页）。
- 与 MCP 的关系：**未找到权威证据**（检索「Agent Communication Protocol MCP relationship IBM」）。证据边界同上（§ 来源清单 条目 20–23）。
- 成熟度与治理：**已并入 A2A 并归档**。仓库横幅：「This repository was archived by the owner on Aug 27, 2025. It is now read-only.」README：「**ACP is now part of A2A under the Linux Foundation!**」 [source: https://github.com/i-am-bee/acp | published/updated: 2025-08-27 归档 | accessed: 2026-12-09]
- LF AI & Data 公告：「Today, we're excited to share that ACP is officially merging with the A2A under the Linux Foundation umbrella」；「the ACP team will be winding down active development and will begin contributing its technology and expertise directly to A2A.」 [source: https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/ | published/updated: 2025-08-29（页面标 Last updated: 2025-09-04） | accessed: 2026-12-09]
- 与 Zed 协议的消歧：「The Agent Communication Protocol, from IBM's BeeAI project, also used the name "ACP". It is a separate protocol for messaging between agents, applications, and humans, and it is not related to the Agent Client Protocol. That project has merged into A2A under the Linux Foundation, and its repository was archived in August 2025.」 [source: https://agentclientprotocol.com/get-started/related-protocols | published/updated: 来源未标注日期 | accessed: 2026-12-09]

---

## Q2 — 每种协议映射到本框架 super↔sub 语义时的可表示性与缺口

映射对象按路径引用 `shared/definitions/superagent-definitions.md` 的下行角色字段块、上行回传要素、消息类封闭集、结算值域与 § Carrier Evidence 封闭表；本节**不复制这些表，也不复述其成员名或成员计数**——每行只写「该语义在协议中有无槽位」这一可表示性判断，读者按路径到 owner 页读成员集。

### Q2.a — A2A

| 本框架语义（owner 页按路径引用） | A2A 中的可表示性 | 缺口 | 处置 |
|------------|------------------|------|------|
| 下行角色字段块（该页 § The super↔sub Protocol 的下行部分） | **不可直接表示**：A2A `Message` 只有 `role` ∈ {`ROLE_USER`, `ROLE_AGENT`} 与 `parts`，没有该块的角色字段槽位 | 该块的全部字段无对应槽位 | **扩展**：只能放进 `Message.metadata`（协议未为其定义语义）；这会让本框架的角色语义变成 A2A 的实现私有约定 |
| 上行回传要素（该页 § The super↔sub Protocol 的上行部分） | **部分可表示**：A2A 的 `Artifact` / `metadata` / `TaskStatus.message` 提供可承载槽位，但与该要素集不一一对应 | 该要素集在协议层无完整性原语——「缺任一要素即回传不完整」的判定在协议层不可见（具体成员按指针到 owner 页读取） | **扩展 + 映射为既有消息类**：该页 § Message classes 是分类 owner，协议事件只作载体；其余放 `metadata` |
| 消息类封闭集（该页 § Message classes） | **部分可表示**：A2A 有 `Message` / `Artifact` / `TaskStatusUpdateEvent` / `TaskArtifactUpdateEvent`，但没有与该封闭集对应的分类 | 协议没有「未分类进度不得上行」的对应约束 | **映射为既有消息类**：以 owner 页的分类为准，协议事件只是载体；未分类进度由本框架侧拒绝上行 |
| 结算值域（该页 § Termination） | **不可表示为判定**：A2A 的 `TaskState` 是**子方声明**的任务状态，与本框架「父方从正证据推导结算值」是不同轴 | 两侧的值域互不覆盖：A2A 有本框架没有的任务状态，本框架也有 A2A 没有的结算值 | **判为不可表示而不采用为判定**：A2A 的 task state 只能作为**载体证据**，结算值仍由该页 § Termination 与 `scripts/python/role-edge-check.py` 从正证据推导 |
| 载体证据（该页 § Carrier Evidence 封闭表） | **不可表示**：A2A 的证据形态是 `Task` / `Artifact` / SSE 事件流，不是该表登记的证据形态 | 无对应 | **判为不可表示而不采用**：采用 A2A 承载即引入新的回传载体，必须走一次 owner 页修订 |
| 完成判定路径（哨兵字面量 + 最后非空行 + 退出记录） | **被替换**：A2A 的终止信号是 `TaskState` 进入终态 + 「The stream MUST close when the task reaches a terminal state」 | 本框架的哨兵比对与退出记录不再是判定依据 | **判为不可表示而不采用**：落在 FR-015「会移除或替换该路径的协议形态 MUST NOT 被采用」 |

### Q2.b — ACP（Agent Client Protocol）

| 本框架语义（owner 页按路径引用） | ACP 中的可表示性 | 缺口 | 处置 |
|------------|------------------|------|------|
| 下行角色字段块 | **不可直接表示**：`session/new` / `session/prompt` 的参数没有该块的角色字段槽位 | 该块的全部字段无对应槽位 | **扩展**：只能放进 `session/prompt` 的内容块或 `_meta`；语义成为实现私有约定 |
| 上行回传要素 | **部分可表示**：`session/update` 的若干通知变体与 stop reason 提供可承载槽位，但与该要素集不一一对应 | 该要素集在协议层无完整性原语，且至少一个成员在 ACP 中无对应槽位（具体成员按指针到 owner 页读取） | **扩展 + 映射为既有消息类**：该页 § Message classes 是分类 owner；其余放 `_meta` |
| 消息类封闭集 | **部分可表示**：`session/update` 的变体集合比该封闭集丰富得多（含 `plan`、`usage_update`、`notice`、`compaction_*` 等） | ACP 没有与该封闭集对应的分类；也没有「未分类进度不得上行」 | **映射为既有消息类**：owner 页分类为准；ACP 的 `notice` / `plan` / `usage_update` 等归为未分类进度，**不得上行** |
| 结算值域 | **不可表示为判定**：ACP 的终止信号是 `session/prompt` 响应的 stop reason（`end_turn` / `max_tokens` / `max_turn_requests` / `refusal` / `cancelled`） | stop reason 是子方声明；两侧的值域互不覆盖 | **判为不可表示而不采用为判定**：stop reason 只能作为载体证据 |
| 载体证据 | **不可表示**：ACP 的证据形态是 JSON-RPC 消息流 | 无对应 | **判为不可表示而不采用**：引入即新载体，须走 owner 页修订 |
| 完成判定路径 | **被替换**：ACP 明确规定「The agent **MUST NOT** write anything to its `stdout` that is not a valid ACP message.」 | 子进程标准流被协议独占；哨兵不再是子方写出的一行日志，而是某个 `agent_message_chunk` 通知内部的一段文本；「最后非空行精确等于哨兵」必须变成另一种判定 | **判为不可表示而不采用**：落在 FR-015 |

### Q2.c — 结论

两种协议都能**承载**结构化回传，但都不能**判定**：两者的终止信号都是子方声明的任务/回合状态，与本框架「父方从正证据推导结算值」是不同轴。两者也都会**替换完成判定路径**（A2A 靠 HTTP 端点与流关闭；ACP 靠独占 stdout）。因此在本框架约束下，这两种协议的**当前规范载体形态都不可采纳**——这不是「协议不好」，而是它们与本框架的完成判定与结算纪律不同轴。

---

## Q3 — 以 `qodercli` 为例：是否暴露任何协议面；能力探测的确定性方法；不支持时的回退判据

### Q3.a — 官方文档声明的协议面

- Headless 模式：「Run it via `qoder --print` to output structured results in Text, JSON, or Stream JSON format.」 [source: https://docs.qoder.com/cli/working-modes | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- 标志：`--print` / `-p`；`--output-format` / `-o`（enum：`text` 默认、`json`、`stream-json`）；`--input-format`（enum：`text` 默认、`stream-json`）；`--mcp-config`；`--strict-mcp-config`；`--allowed-mcp-server-names`；`--resume` / `--session-id` / `--continue` / `--fork-session`；`--remote` / `--remote-session`。 [source: https://docs.qoder.com/cli/cli-reference | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- **ACP**：「`--acp` — Start as an ACP server for integration via standard input/output by clients implementing the ACP protocol, such as Zed.」启动命令 `qoder --acp`；Zed 配置用 `"command": "qoder", "args": ["--acp"]`；经 ACP 支持的 MCP 类型「Stdio, SSE, Streamable HTTP」；ACP 客户端鉴权经 `QODER_PERSONAL_ACCESS_TOKEN` 或 `qoder login`。 [source: https://docs.qoder.com/cli/acp | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- Agent SDK：「Qoder Agent SDK lets you call Qoder AI capabilities from TypeScript, Python, or Java」；TypeScript `npm install @qoder-ai/qoder-agent-sdk`；Java `com.qoder.sdk:qoder-agent-sdk:VERSION`（「The Java SDK does not bundle qodercli. On first start it downloads the CLI version pinned to this SDK release」）。Python 包名未在抓取到的页面中出现。 [source: https://docs.qoder.com/cli/sdk/quick-start | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**`--remote` / `--remote-session` / `remote-control` 的处置**（本节不把它们计入通道协议面）：这三项是宿主 CLI 的**远程控制与守护面**（本机 `--help` 原文把 `remote-control` 子命令描述为「Start the remote-control daemon」），不是 agent 间通信协议面，因此**不在** `contracts/channel-owner.contract.md` C-009 表一的协议面描述符集内，本特性不为它们建立描述符行。理由有二：① 它们的语义是「把本机 CLI 暴露给远端控制」，与 super↔sub 的下行/上行载荷语义不同轴；② 守护进程形态落在 `requirements.md` FR-021 的「零新增机制」封闭成员集内，即使将来为它们建行，其载体形态也不可采纳。本机实测未对这三项发起任何会话（探测零副作用边界，见 § Q3.c）。

### Q3.b — 本机实测（2026-12-09，`qodercli` 1.1.108）

实测读数见 § 本机实测。要点：

1. **`--acp` 是隐藏标志**：`qodercli --help` 的输出中**没有** `--acp`（对 help 全文 grep `acp` / `agent client` 命中 0）。而 `qodercli --__bogus_flag__` 会以退出码 1 报「error: unknown option」，说明 commander 的未知选项拒绝是生效的——因此 `--acp` 被接受不是「未知选项被忽略」，而是**该选项存在但未在 help 中列出**。
2. **`--acp` 确实是一个可用的 ACP v1 服务端**：向其 stdin 写入一条 `initialize` 请求，得到 stdout 上的 JSON-RPC 响应，含 `protocolVersion: 1`、`agentInfo {name: "qoder-cli", title: "Qoder CLI", version: "1.1.108"}`、`agentCapabilities {loadSession: true, sessionCapabilities{...}, promptCapabilities{image, embeddedContext}, mcpCapabilities{http, sse}, _meta.qoder.promptQueueing}` 与 `authMethods [{id: "qodercli-login", ...}]`。
3. **A2A 面不存在**：可执行文件中 `agent-card.json`、`A2A-Version`、`SendStreamingMessage`、`supportedInterfaces`、`tasks/pushNotificationConfig` 命中数均为 0。
4. **MCP 是客户端面**：`mcp` 子命令是「Configure and manage MCP servers」（add / add-json / remove / get / list / enable / disable / reset-project-choices）；可执行文件中 `mcp serve` 命中 0。二进制中的 `jsonrpc` 字符串来自内嵌的 MCP 客户端 SDK（含 `initialize`、`notifications/cancelled`、progress handler）。

**这条实测对本特性的设计后果**：任何基于**声明面读取**（`--help`）的探测都会把 `qodercli` 读成「未声明协议面」，与事实相反。因此探测必须是**对可执行文件的确定性静态标记扫描**（零进程、零端口、零写入），而不是声明面读取或握手。

### Q3.c — 能力探测的确定性方法（可复算）

探测按 `contracts/capability-probe.contract.md` C-024 的封闭阶梯与 `contracts/channel-owner.contract.md` C-009 的两张封闭表执行：

1. 解析目标 CLI 名到可执行文件路径；不可解析 → `unsupported` / `cli-not-found`。
2. 读取该可执行文件的字节；读取失败 → `undetermined` / `surface-unreadable`；超出声明的时间上界 → `undetermined` / `surface-timeout`。
3. 按 C-009 表一的**合取**标记集逐条匹配字节：零个协议命中 → `unsupported` / `no-protocol-surface-declared`。
4. 一个协议命中 → 按该协议规范规定的载体形态查 C-009 表二取读数与理由；该协议在表二中无行 → `undetermined` / `envelope-unverifiable`。

**理由码 `no-protocol-surface-declared` 的读法**（消除「声明面」一词的历史歧义）：该标识是本线沿用的稳定理由码，其**语义**是「可执行文件中没有任何**描述符集内**的协议面标记命中」，判定输入是文件字节而不是 `--help` 声明面——§ Q3.b 与 § 本机实测 已判定声明面读取不可用作探测。标识中的 `declared` 一词因此指「描述符集所声明的协议面」，MUST NOT 被读作「CLI 的 `--help` 声明」。该标识的字面改名留待后续特性（其字面量已被 `tasks.md` 的任务行内联，本阶段不改）。

**为什么可复算**：扫描对象是固定字节，匹配是纯字符串包含，标记集与形态表都是 owner 页的封闭常量；不依赖时间、随机数、网络、环境变量或任何跨运行状态。本机实测三次扫描的输出 SHA-256 逐字节相同（读数见 § 本机实测）。

**为什么零副作用**：探测只**读**一个文件。它不执行目标 CLI、不启动其任何子命令、不绑定端口、不打开监听套接字、不作为服务端接受连接、不启动任何协议端点进程、不与目标 CLI 建立任何会话、不写盘。**「不写盘」的主语是探测动作本身**：探测脚本不写任何文件；探测**记录**（`data-model.md` E-4 的逐件文件）由**调用方**在派发前写入既有派发日志目录（`contracts/capability-probe.contract.md` C-022 拥有该分工）。因此「探测零副作用」与「探测记录是既有派发日志目录下的逐件文件」不矛盾——前者约束探测动作，后者约束调用方的记录动作。

**为什么标记集合取**：单条标记会假阳性。本机实测显示通用枚举名 `TASK_STATE_WORKING` 在 `qodercli` 二进制中命中 2 次（该 CLI 完全没有 A2A 面），而 A2A 的合取标记集（`agent-card.json` ∧ `A2A-Version` ∧ `SendStreamingMessage`）命中 0。合取把这种假阳性压到零。

### Q3.d — 不支持时的回退判据

`qodercli` 1.1.108 的探测读数：

| 字段 | 值 |
|------|-----|
| `matched_protocol` | `acp` |
| `carrier_shape` | `stdio-protocol` |
| `capability_reading` | `unsupported` |
| `capability_reason` | `transport-conflicts-completion-path` |
| `channel` | `stdio` |
| `channel_reason` | `capability-unsupported` |

**回退判据**（`transport-conflicts-completion-path` 的成立理由）：ACP v1 规范规定唯一传输是 stdio，且「The agent **MUST NOT** write anything to its `stdout` that is not a valid ACP message.」采用它会让子进程标准流被协议独占，本框架的完成判定路径（完成哨兵字面量 + 「最后非空行」判定 + 退出记录）就不再是判定依据——哨兵会变成某个 `agent_message_chunk` 通知内部的一段文本，「最后非空行精确等于哨兵」必须被替换成另一种判定。FR-015 规定会移除或替换该路径的协议形态 MUST NOT 被采用，因此按具名回退处理。

**注意这不是「qodercli 不支持协议」**：它支持 ACP。读数表达的是「它支持的协议形态落在不可采纳的载体上」。读者据此能分辨三件事：没有协议面 / 有协议面但载体与完成判定路径冲突 / 有协议面但需要端口。

**新增字段与既有同名字段的边界**（三组，MUST NOT 混同）：

1. `channel` / `channel_reason`（本线新增，落在既有 attempt / sidecar 记录的**附加字段**上）vs `return_channel`（`shared/definitions/superagent-definitions.md` § The super↔sub Protocol 下行角色字段块的字段之一，落在**派发载荷**上）。两者词根相同、语义不同：前者是本次派发**选中的通道身份**与其理由（值域归 owner 页新增的 `## Communication Channel (通信通道)` 节，见 § Q6），后者是下行载荷中**声明回传通道**的角色字段（值域归 owner 页既有节）。本线的通道字段 MUST NOT 进入下行角色字段块，也 MUST NOT 改名或覆盖 `return_channel`——否则该块即成为 owner 页 § The super↔sub Protocol 禁止的「第八个角色字段」。
2. `carrier_shape`（本线新增，值域是 C-009 表二的载体形态描述符）vs `carrier`（既有 attempt 记录字段，值域是 owner 页 § Carrier Evidence 的 C1–C6 派生词表，`skills/internal/create-team/scripts/dispatch.sh` 写入 `c2-subprocess`）。两者**正交**：`carrier` 回答「这次执行用哪种载体证据形态」，`carrier_shape` 回答「目标 CLI 的协议面以哪种传输形态承载」。两值域不交，同一条 attempt 记录上可并存，MUST NOT 互相覆盖或互作默认值。`carrier` 的字面量归 owner 页 § Carrier Evidence 与既有写入方，本线不改它。
3. `channel`（本线新增的派发记录字段）vs `channel`（`scripts/python/validate-decision-tensions.py` 的 JSON 报告键，承载该校验器自身的严重级通道读数）。两者 artifact 不同、值域不同（`protocol` / `stdio` vs `{"value_domain": ..., "high": ...}`），MUST NOT 混同；本线的字段只出现在派发 attempt / sidecar 记录与探测记录中。

---

## Q4 — 其它宿主 agent CLI 的协议支持现状（只做事实记录，不做适配承诺）

| CLI | 结构化输出形态 | 服务端 / 协议形态 | SDK 入口 | MCP 面 | 插件面 |
|-----|----------------|------------------|---------|-------|--------|
| `claude` | `--output-format text\|json\|stream-json`；`--input-format text\|stream-json`；`--json-schema` | `claude remote-control`（server mode）、`claude gateway`、`claude daemon`、`claude self-hosted-runner`；官方 CLI 参考中**没有** JSON-RPC / HTTP agent server 的记载 | Agent SDK（Python 与 TypeScript） | `claude mcp`（add / login / logout）、`--mcp-config`；**官方参考中没有 `mcp serve`** | `claude plugin`、`--plugin-dir`、`--plugin-url`、hooks、skills |
| `codex` | `codex exec`「stream[s] structured output for logs」（**该引文无来源三元组**：确切标志名与出处未取得权威证据，本行不作为已核实事实） | `codex app-server` — 双向 JSON-RPC over stdio；`codex mcp-server`（MCP over stdio） | Codex SDK（TypeScript，`@openai/codex-sdk`；**包名与版本仅见于搜索结果摘要、未实际抓取**，见 § 来源清单 的「仅搜索结果摘要」段，不作为已核实事实） | `codex mcp-server`（Codex 作为 MCP 服务端） | skills / MCP 集成 |
| `opencode` | `opencode run --format json`（NDJSON）；`opencode session list --format json` | `opencode serve`（HTTP API + web server，OpenAPI 3.1.0，209 operations / 601 schemas）；`opencode api`；`opencode acp`（ACP v1 over stdio，「doesn't open a network port for ACP」） | `@opencode/sdk`（嵌入式宿主，「opens no HTTP listener」）、`@opencode/client` | `opencode mcp` | `opencode plugin`；Server / TUI / GUI / RPC 插件面 |
| `hermes` | `hermes chat --format stream-json`（JSONL 事件）；`hermes -z`；`--usage-file` | `hermes gateway`（HTTP API + WebSocket，`hermes-gateway-v1`）；`hermes serve`（已弃用）；`hermes acp`（ACP server）；`hermes peer`（agent-to-agent） | 未找到已发布 SDK 包的权威证据 | `hermes mcp`；作为 MCP 服务端运行是 `mcp-serve` 插件 | `hermes plugins` / `skills` / `bundles` / `hooks` |
| `copilot` | `--output-format text\|json`（json = JSONL）；`-p/--prompt`；`-s/--silent`；`--stream on\|off` | `--acp`（「Start as Agent Client Protocol server」）；`--server` / `--headless` 作为 legacy SDK server 启动被引用 | `@github/copilot-sdk`（随扩展注入，可用 `--extension-sdk-path` 覆盖） | `copilot mcp`；`--additional-mcp-config` 等 | `copilot plugin`、`--plugin-dir`、`copilot skill`、`copilot instruction`、`copilot lsp` |

逐条来源：

- `claude` 非交互与输出格式：[source: https://code.claude.com/docs/en/headless | published/updated: 来源未标注日期 | accessed: 2026-12-09]；[source: https://code.claude.com/docs/en/cli-reference | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- `claude` Agent SDK：[source: https://code.claude.com/docs/en/agent-sdk/overview | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- `codex` App Server 与 MCP server：「The critical link between them? The Codex App Server, a client-friendly, bidirectional JSON-RPC API.」；「Run `codex mcp-server` and connect from any MCP client that supports stdio servers」 [source: https://openai.com/index/unlocking-the-codex-harness/ | published/updated: 2026-02-04 | accessed: 2026-12-09]
- `codex` 仓库：[source: https://github.com/openai/codex | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- `opencode` 命令与服务端：[source: https://opencode.ai/docs/cli/commands/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]；[source: https://opencode.ai/docs/build/api/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- `opencode` ACP：「`opencode acp` runs OpenCode as an Agent Client Protocol agent … The client starts `opencode acp` as a child process. The two exchange newline-delimited JSON-RPC messages over stdin and stdout, using ACP protocol version 1.」 [source: https://opencode.ai/docs/cli/acp/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- `opencode` SDK：「`@opencode/sdk` hosts OpenCode directly inside your application… It opens no HTTP listener and adds no network hop between the client and server.」 [source: https://opencode.ai/docs/build/sdk/ | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- `hermes` CLI 参考（含 `--format stream-json`、`hermes acp`、`hermes gateway`、`hermes peer`、`hermes mcp`）：[source: https://hermesagent.com/docs/reference/cli-commands | published/updated: 来源未标注日期 | accessed: 2026-12-09]
- `copilot` 命令参考（含 `--acp`、`--output-format`、`--extension-sdk-path`、`copilot mcp`）：[source: https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**本节只做事实记录，不做适配承诺**（FR-029）。上表不构成「框架将为这些 CLI 适配协议通道」的承诺；未适配的 CLI 保持 stdio 通道。

**一个跨 CLI 的结构性观察**：`opencode acp`、`hermes acp`、`copilot --acp` 与 `qodercli --acp` 都是 **ACP over stdio**。因此「ACP 面存在」在多个宿主 CLI 上都成立，而它们**全部**落在同一个不可采纳的载体形态（`stdio-protocol`）上。`codex app-server` 同样是双向 JSON-RPC over stdio。这是本特性把载体形态（而不是协议名）作为判定键的直接理由。

---

## Q5 — 所选协议形态如何满足「不引入常驻服务、守护进程、调度器、第二 registry、第二状态面、集成队列」

**本特性不实现任何协议承载**，因此该约束在通道侧**平凡满足**：变更集里没有服务端、没有监听循环、没有调度器、没有第二 registry、没有第二状态面、没有集成队列。交付形态全部落在提示词、一个只读探测脚本、既有脚本/配方的附加字段写入与文档之内（`contracts/engineering-discipline.contract.md` C-055 / C-056）。

**通道形态的可采纳边界**（`contracts/channel-owner.contract.md` C-009 表二）：唯一可采纳的载体形态是 `local-socket-protocol`——随派发起止、不留跨运行持久状态、不成为守护进程 / 调度器 / 队列 / 第二状态面的一次性本地套接字或 fd 对。两种已知协议都不落在它上面：

- **A2A**：规范要求 HTTP(S) 传输与 `/.well-known/agent-card.json` 发现 URI。承载它需要一个 HTTP 服务端；即使做成随派发起止的一次性进程，它也必须**绑定端口**才能提供 well-known URI 语义，而 `http-port-protocol` 落在 `envelope-requires-port`（`unsupported`）。此外 A2A 的鉴权模型（OpenAPI 3.2 security scheme、OAuth2、mTLS、HTTPS 强制）在本地父子进程边上没有对应语义。**A2A 命中时的探测理由码唯一为 `envelope-requires-port`（读数 `unsupported`）**——§ Q2.a 中「引入新载体须走 owner 页修订」「落在 FR-015」等句子是**设计处置理由**（为什么不采用该承载），不是探测理由码，MUST NOT 被读作第二个理由码。
- **ACP（Agent Client Protocol）**：v1 规范只定义 stdio 一种传输，且 agent 的 stdout 被协议独占。它不需要端口、不是守护进程——这一点是满足的——但它**替换完成判定路径**，落在 `transport-conflicts-completion-path`（`unsupported`）。ACP 规范允许自定义传输（「Agents and clients **MAY** implement additional custom transport mechanisms … The protocol is transport-agnostic」），且 Streamable HTTP 远程传输「is being specified in the transport RFD」、v2 Preview 明确「Remote transports aren't [in this Preview]」——因此**今天不存在**一个已规范化的非 stdio ACP 载体。

**探测侧的边界**（`contracts/capability-probe.contract.md` C-022）：探测只读一个文件，**不启动任何进程**（常驻或一次性）、不绑定端口、不打开监听套接字、不作为服务端接受连接、不启动协议端点、不建立会话、**探测动作本身不写盘**（探测记录由调用方写入，见 § Q3.c 的分工句）。因此探测零副作用与不占用端口两条硬边界**同时**满足，且不需要对 A-04 的括号句作任何放宽读法。

---

## Q6 — 若协议通道构成新回传载体，owner 页各节需如何修订，判定引擎契约测试如何同步

**本特性的裁定：不引入新回传载体。** 通道维度只对既有载体形态分类，没有实现任何协议承载，因此：

**新增节（唯一）**：除下表既有各节的修订判定外，本特性在 owner 页**新增恰一节** `## Communication Channel (通信通道)`，位置为 § The super↔sub Protocol 之后、§ Termination 之前；其内容与义务归 `contracts/channel-owner.contract.md` C-001…C-019 与 C-080。下表各行的「否，零改动」判定只指**既有节**。

| owner 页节 / 框架文件 | 本特性是否修订 | 理由与显式裁定 |
|------------|----------------|------|
| § The super↔sub Protocol | **否，零改动** | 该节把下行封闭在角色字段块内，并显式规定该块「never an eighth role field」。**裁定**：本线六个选择记录字段的落点、值域与 owner 均不在该节——`channel`（`protocol` / `stdio`）与 `channel_reason`（封闭四值）的值域与落点见 `data-model.md` E-3 / E-1 与 `contracts/channel-owner.contract.md` C-006；`capability_reading` / `capability_reason` 的值域见 `data-model.md` E-2，选择记录上的取值 MUST 与所引用探测记录（`data-model.md` E-4，由调用方写入既有派发日志目录的逐件文件、不是第二状态面）的同名读数一致；`channel_preference` 是派发声明输入，封闭两值 `auto` / `stdio-only`、缺省 `auto`，其具名定义与设定者的唯一 owner 是 `requirements.md` FR-003，落点同为 E-3 的既有记录附加字段（或派发配方）；`capability_probe_ref` 是指向 E-4 探测记录的仓库相对路径，非空且 MUST 可解析，形态归 `data-model.md` E-3 / E-4。六者全部落在**既有 attempt / sidecar 记录的附加字段**上，MUST NOT 进入派发载荷的下行角色字段块，MUST NOT 成为第八个角色字段，也 MUST NOT 改名或覆盖该块已有的 `return_channel`（边界见 § Q3.d 第 1 组） |
| § Carrier Evidence | **否，零改动** | 没有新载体需要登记；C-009 表二的 `local-socket-protocol` 是**保留形态**，今天没有任何协议映射到它。**裁定**：探测记录 `<label>.channel-probe.json` 是**派发前**的记录，不是结算判定的正证据，因此不进入该表的证据形态列；它由调用方写入既有派发日志目录（§ Q3.c 的分工句），判定引擎按其已知后缀白名单扫描该目录时不会匹配到它（`scripts/python/role-edge-check.py` 的 `LOG_RECORD_SUFFIXES` 白名单读数），因此既不干扰结算，也不构成第二份载体证据 |
| § Termination | **否，零改动** | 协议通道不构成第二套判定；结算仍由既有 owner 与既有引擎从正证据推导。**裁定**：该节 § Contract Version and Legacy 以 `settlement_version` 判定版本承载；本线向既有 `<label>.attempt` 追加的字段是**加性**的，既有记录与新增记录都仍带 `settlement_version: 1`，本线不引入新版本号、不改该节的版本判定；该节 § Settlement Violations 的「carrier-private judgment copy」禁令约束的是**判定副本**，探测记录只承载读数与理由、不承载任何结算判定，因此不落入该禁令 |
| § Zero Second Mechanism | **否，零改动** | 通道维度分类载体形态，本身不是 transport；通道身份是既有载体记录上的附加字段，探测记录是既有派发日志目录下的逐件文件。**裁定**：本线新增字段的字面名含 `channel` 一词，但该词指**通信通道分类成员**（`protocol` / `stdio`），与该节禁止新增的「transport 或通知通道」不是同一对象；实现阶段在**新增的** `## Communication Channel (通信通道)` 节（见本节首段）MUST 写一句显式边界声明，使该消歧在 owner 页上可读（`requirements.md` § Key Entities 的 Channel 条目已登记三对象消歧） |
| `scripts/python/role-edge-check.py` | **否，零改动** | 该引擎读取 attempt 载荷时只要求 `attempt_id` / `parent_identity` / `started_at`，其余字段按 `payload.get(...)` 取用；新增附加字段被忽略 |
| `tests/contract/test_role_edge_engine.py` | **否，零改动** | 引擎动作集、退出码与违例种类集合零新增 |
| `skills/internal/run-agent/references/dispatch-preflight.md` | **是，附加段（独立判定）** | 该文件自述是 preflight 的**唯一权威落点**（三技能侧仅存引用），其检查③已覆盖「子代理 CLI 可用性与版本」。能力探测以**独立附加段**落在该文件（`contracts/channel-owner.contract.md` C-016 / `contracts/capability-probe.contract.md` C-031 / C-032），**不是**五族前置检查的第五族或表内成员项；该文件「检查先于派发：任一项不通过，MUST NOT 进入派发」的通则以五族表项为范围、本特性零改动它——探测的 `unsupported` / `undetermined` 读数是**通道选择的输入**，按 `channel-owner.contract.md` C-006 / C-028 落 `stdio` 通道并具名回退，**不停线派发**，也不改变五族任一族的既有失败处置；探测入口不可用按 FR-009 记「无法判定」并同样保守回退。**记录面**：该文件规定检查结论以「每项 ≤3 行摘要」写入调用方的状态脊 / 派发凭证的前置检查段——探测段 MUST 遵守同一记录面（摘要进凭证），而完整探测记录另落既有派发日志目录的逐件文件（`data-model.md` E-4），两者是同一读数的两种粒度，MUST NOT 被读作两个记录面 |
| `skills/internal/run-agent/SKILL.md` | **是，转引用** | 该文件 § Role-edge downlink 的载荷块逐字列出了下行角色字段块的全部标识符，同时在同一句中声明「never copied here」，构成自相矛盾的第二份枚举（analyze `A-11`）。本线改动面覆盖该文件，因此实现阶段 MUST 把该块改为按路径引用 owner 页 § The super↔sub Protocol，并保留「never copied here」的语义；本阶段不改该文件（框架源在本阶段写域之外） |

**条件修订义务保留**（`contracts/channel-owner.contract.md` C-014）：若后续特性引入新的回传载体，其登记 MUST 经 § Carrier Evidence 与 § Termination 的一次显式有据修订，并同步判定引擎的契约测试；MUST NOT 在别处私建第二份载体表或第二份结算副本。本条款不授权本特性作该修订。

**若未来真的引入协议承载，修订面将是**：§ Carrier Evidence 增加一行（该载体的证据形态与形态 owner）；§ Termination 的每值正证据要求可能需要说明该载体如何提供所需正证据（结算值域、每值正证据要求与其独立验证机制的封闭成员集均由该节拥有，本节不复述）；§ Zero Second Mechanism 需要一次显式有据修订，把「不新增 transport」的边界与该承载的实际形态对齐；判定引擎的契约测试需要同步。本特性**不预判**这些修订的具体内容。

---

## Q7 — 每条外部事实的证据三元组如何采集，来源冲突如何记录

**采集**：每条外部事实以 `[source: <URL> | published/updated: <日期或「来源未标注日期」> | accessed: 2026-12-09]` 结尾。日期取页面自身标注的发布/更新日期；页面未标注时写「来源未标注日期」，不推测。抓取失败的 URL 记录在 § 来源清单 的「抓取失败」段且**不作为证据**；仅出现在搜索结果摘要中、未实际抓取的页面明确标注为「仅搜索结果摘要」。义务本身归 `contracts/research.contract.md` C-072，本节只写本文件的执行形态。

**冲突记录**：来源冲突如实记录两侧原文与各自 URL，不做调和式改写，不静默择一，见 § 冲突（义务归 C-076；§ 冲突 开头登记了本节全部条目的三元组）。

**本机实测事实**不适用三元组，改为给出可复算命令与读数，见 § 本机实测。

---

## 本机实测

环境：`/storage/project/cloud-native-ai/spec-kit`，2026-12-09。目标：`qodercli` 1.1.108，解析路径 `/home/agent/.qoder/bin/qodercli/qodercli-1.1.108`（符号链接 `/home/agent/.local/bin/qodercli` 指向它），文件大小 210405552 字节。

### 身份与版本

```text
$ command -v qodercli
/home/agent/.local/bin/qodercli

$ qodercli --version
1.1.108
```

### 声明面（`--help`）中不存在 `--acp`

```text
$ qodercli --help 2>&1 | grep -i -n "acp\|agent client"
（无输出，grep 退出码 1）
```

`--help` 全文列出的选项包括 `-d/--debug`、`-m/--model`、`--reasoning-effort`、`--thinking`、`--thinking-budget`、`--context-window`、`-i/--prompt-interactive`、`-w/--cwd`、`--config-dir`、`--worktree`、`--permission-mode`、`--dangerously-skip-permissions`、`--allowed-mcp-server-names`、`--tools`、`--allowed-tools`、`--disallowed-tools`、`--attachment`、`--plugin-dir`、`-c/--continue`、`--fork-session`、`-r/--resume`、`-n/--name`、`--session-id`、`--list-sessions`、`--delete-session`、`--add-dir`、`-o/--output-format`、`--input-format`、`--max-output-tokens`、`-p/--print`、`--no-session-persistence`、`--agent`、`--agents`、`--append-system-prompt`、`--system-prompt`、`--output-style`、`--max-model-request-retries`、`--mcp-config`、`--strict-mcp-config`、`--setting-sources`、`--settings`、`-v/--version`、`--list-models`、`--remote-session`、`--remote-control`、`--remote`、`-h/--help`。子命令包括 `hooks`、`update`、`rollback`、`plugins`、`mcp`、`commit`、`agents`、`skills`、`edit-skill-overrides`、`feedback`、`security`、`login`、`status`、`remote-control`、`sites`、`wiki`。**其中没有 `--acp`。**

### 未知选项被拒绝（对照组）

```text
$ qodercli --__bogus_flag__ </dev/null
error: unknown option '--__bogus_flag__'
（退出码 1）
```

### `--acp` 是一个可用的 ACP v1 服务端（隐藏标志）

```text
$ printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":1,"clientCapabilities":{"fs":{"readTextFile":false,"writeTextFile":false}}}}' \
  | timeout 25 qodercli --acp
{"jsonrpc":"2.0","id":1,"result":{"protocolVersion":1,"authMethods":[{"id":"qodercli-login","name":"Use qodercli login","description":"Use your existing qodercli login for this agent. If needed, sign in from qodercli first."}],"agentInfo":{"name":"qoder-cli","title":"Qoder CLI","version":"1.1.108"},"agentCapabilities":{"loadSession":true,"sessionCapabilities":{"additionalDirectories":{},"close":{},"delete":{},"fork":{},"list":{},"resume":{}},"promptCapabilities":{"image":true,"embeddedContext":true},"mcpCapabilities":{"http":true,"sse":true},"_meta":{"qoder":{"promptQueueing":true}}}}}
（退出码 0；stderr 为空）
```

以空 stdin 运行时 `qodercli --acp </dev/null` 退出码 0，stdout 与 stderr 均为空（读 EOF 后干净退出）。

### 静态标记扫描读数（探测的判定输入）

```text
$ B=/home/agent/.qoder/bin/qodercli/qodercli-1.1.108
$ for pat in 'session/prompt' 'session/new' 'session/cancel' 'agentCapabilities' 'authMethods' 'promptCapabilities' 'loadSession' '--acp' 'acp-server' 'Agent Client Protocol' 'Start as an ACP server'; do
    printf '%s=%s\n' "$pat" "$(grep -a -c -o -F -- "$pat" "$B" | head -1)"; done
session/prompt=2
session/new=4
session/cancel=2
agentCapabilities=3
authMethods=3
promptCapabilities=3
loadSession=22
--acp=3
acp-server=0
Agent Client Protocol=0
Start as an ACP server=0
```

**ACP 合取标记集**（`session/prompt` ∧ `session/new` ∧ `agentCapabilities` ∧ `authMethods`）→ **命中**。

### A2A 标记集读数

```text
$ for pat in 'agent-card.json' 'SendStreamingMessage' 'TASK_STATE_WORKING' 'tasks/pushNotificationConfig' 'A2A-Version' 'supportedInterfaces'; do
    printf '%s=%s\n' "$pat" "$(grep -a -c -o -F -- "$pat" "$B" | head -1)"; done
agent-card.json=0
SendStreamingMessage=0
TASK_STATE_WORKING=2
tasks/pushNotificationConfig=0
A2A-Version=0
supportedInterfaces=0
```

**A2A 合取标记集**（`agent-card.json` ∧ `A2A-Version` ∧ `SendStreamingMessage`）→ **零命中**。

**单条标记假阳性的实证**：`TASK_STATE_WORKING` 命中 2 次，而该 CLI 完全没有 A2A 面。这直接证明标记集必须合取。

### 其它协议相关字符串

```text
agent2agent=0
agent-card=0
agentCard=0
well-known/agent=0
json-rpc=0
agent-client-protocol=0
mcp serve=0
jsonrpc=9
stream-json=35
```

`jsonrpc` 的 9 次命中经上下文提取确认来自内嵌的 MCP **客户端** SDK（含 `initialize`、`notifications/cancelled`、progress handler），不是 MCP 服务端面；`mcp serve` 零命中。

### 扫描确定性（三次逐字节相同）

```text
$ for i in 1 2 3; do grep -a -o -F -e 'session/prompt' -e 'session/new' -e 'agentCapabilities' -e 'authMethods' -e '--acp' "$B" | sort | sha256sum; done
4719e457a9cbf7062f16d868082f228429aeceb689acca5b7b228d1bc9068191  -
4719e457a9cbf7062f16d868082f228429aeceb689acca5b7b228d1bc9068191  -
4719e457a9cbf7062f16d868082f228429aeceb689acca5b7b228d1bc9068191  -
```

### 声明面读取的确定性（对照，说明它为何仍不可用作探测）

```text
$ for i in 1 2 3; do qodercli --help 2>&1 | sha256sum; done
e35022bc1ac2ac67ad5e1e409a42e5b359fe91023a8bf1b142b1d5dc17c71070  -
e35022bc1ac2ac67ad5e1e409a42e5b359fe91023a8bf1b142b1d5dc17c71070  -
e35022bc1ac2ac67ad5e1e409a42e5b359fe91023a8bf1b142b1d5dc17c71070  -
```

声明面读取本身是确定性的——但它**读不到 `--acp`**，因此不能作为探测。

### 本仓不存在任何协议面（复算）

```text
$ grep -rn -E 'A2A|ACP|Agent2Agent|Agent Client Protocol' docs/ shared/ skills/ .specify/shared/ .specify/skills/ .specify/docs/ 2>/dev/null | wc -l
0
```

（2026-12-09 实测；与 requirements.md § 现状锚点 的读数一致。）

---

## 冲突

以下冲突**如实记录两侧原文与各自 URL，不做调和式改写**。本节各条所引外部事实的三元组统一登记在下表（每条冲突的每一侧各一行；`published/updated` 取页面自身标注，未标注时写「来源未标注日期」，不推测）——本节正文中不再逐句重复三元组。

| 冲突 | 侧 | source | published/updated | accessed |
|------|----|--------|-------------------|----------|
| 1 | v1.0 | https://a2a-protocol.org/latest/specification/ | 来源未标注日期（页面标 Latest Released Version 1.0.0） | 2026-12-09 |
| 1 | v0.3.0 | https://a2a-protocol.org/v0.3.0/specification/ | 来源未标注日期（页面标 Latest Version 0.3.0） | 2026-12-09 |
| 2 | v1.0 | https://a2a-protocol.org/latest/specification/ | 来源未标注日期 | 2026-12-09 |
| 2 | v0.3.0 | https://a2a-protocol.org/v0.3.0/specification/ | 来源未标注日期 | 2026-12-09 |
| 3 | v1.0 | https://a2a-protocol.org/latest/specification/ | 来源未标注日期 | 2026-12-09 |
| 3 | v0.3.0 | https://a2a-protocol.org/v0.3.0/specification/ | 来源未标注日期 | 2026-12-09 |
| 4 | v1.0 | https://a2a-protocol.org/latest/specification/ | 来源未标注日期 | 2026-12-09 |
| 4 | v0.3.0 | https://a2a-protocol.org/v0.3.0/specification/ | 来源未标注日期 | 2026-12-09 |
| 5 | LF 新闻稿 | https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents | 2025-06-23 | 2026-12-09 |
| 5 | A2A 博文 | https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ | 2026-08-27 | 2026-12-09 |
| 6 | transports 页 | https://agentclientprotocol.com/protocol/v1/transports | 来源未标注日期 | 2026-12-09 |
| 6 | introduction 页 | https://agentclientprotocol.com/get-started/introduction | 来源未标注日期 | 2026-12-09 |
| 6 | v2 Preview 公告 | https://agentclientprotocol.com/announcements/acp-v2-preview | 2026-11-20 | 2026-12-09 |
| 7 | zed.dev | https://zed.dev/acp | 来源未标注日期（列出 2025-08-27 … 2025-10-16 的带日期博文） | 2026-12-09 |
| 7 | governance 页 | https://agentclientprotocol.com/community/governance | 来源未标注日期 | 2026-12-09 |
| 8 | LF AI & Data 博文 | https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/ | 2025-08-29（页面标 Last updated: 2025-09-04） | 2026-12-09 |
| 8 | IBM Research 项目页 | https://research.ibm.com/projects/agent-communication-protocol | 来源未标注日期（列出 2025-03-14 … 2025-06-13 的带日期资源） | 2026-12-09 |
| 8 | GitHub 归档横幅 | https://github.com/i-am-bee/acp | 2025-08-27 归档 | 2026-12-09 |
| 9 | Qoder 官方文档 | https://docs.qoder.com/cli/acp | 来源未标注日期 | 2026-12-09 |
| 9 | 本机实测 | 本机（`qodercli` 1.1.108），命令与读数见 § 本机实测 | 2026-12-09 实测 | 2026-12-09 |
| 10 | Qoder 官方文档 | https://docs.qoder.com/cli/acp | 来源未标注日期 | 2026-12-09 |
| 10 | 实际抓取页 | https://agentclientprotocol.com/get-started/introduction ；https://agentclientprotocol.com/protocol/v1/overview | 来源未标注日期 | 2026-12-09 |
| 11 | Copilot CLI 参考 | https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference | 来源未标注日期 | 2026-12-09 |

> 冲突 11 的两侧引文同出一页（该页 `--remote` 行与 `--plugin-dir` 行），其三元组相同；该页未把 `--server` / `--headless` 本身列入选项表，且未抓取到专门的 server 模式文档——这一点按「未取得权威证据」记录，不推测。

### 冲突 1 — A2A 的「最新版本」

- `https://a2a-protocol.org/latest/specification/`：「**Latest Released Version** `1.0.0` … **Previous Versions** `0.3.0`, `0.2.6`, `0.1.0`」。
- `https://a2a-protocol.org/v0.3.0/specification/`：「**Latest Version** `0.3.0` … **Previous Versions** `0.2.6`, `0.2.5`, `0.2.4`, `0.2.0`, `0.1.0`」。
两侧均于 2026-12-09 抓取。

### 冲突 2 — A2A 任务状态的命名与拼写跨版本不一致

- v1.0：`TASK_STATE_CANCELED`（单 L）；`TASK_STATE_AUTH_REQUIRED` 描述为「This is an interrupted state.」
- v0.3.0 gRPC 枚举：`TASK_STATE_CANCELLED = 5`（双 L）；其 `TASK_STATE_AUTH_REQUIRED` 注释为「Authentication is expected to come out-of-band thus this is not an interrupted or terminal state.」
- v0.3.0 JSON-RPC 枚举使用小写连字符字符串，并多出一个 `unknown` 状态。
v1.0 的「interrupted state」与 v0.3.0 gRPC 注释的「not an interrupted or terminal state」**直接互相矛盾**。

### 冲突 3 — A2A JSON-RPC 方法命名

- v1.0：「**Method Naming:** PascalCase method names matching gRPC conventions (e.g., `SendMessage`, `GetTask`)」——方法为 `SendMessage`、`SendStreamingMessage`、`GetTask`、`ListTasks`、`CancelTask`、`SubscribeToTask`、`GetExtendedAgentCard`。
- v0.3.0：「Method names follow the pattern `{category}/{action}` (e.g., `"message/send"`, `"tasks/get"`)」——方法为 `message/send`、`message/stream`、`tasks/get`、`tasks/cancel`、`tasks/resubscribe`、`agent/getAuthenticatedExtendedCard`。

### 冲突 4 — A2A Agent Card 的接口声明字段

- v1.0：`supportedInterfaces`（有序数组；「The first entry is preferred.」）。
- v0.3.0：「Agents **MUST** declare all supported transports in their `AgentCard` using the `preferredTransport` and `additionalInterfaces` fields.」

### 冲突 5 — A2A 生态规模

- LF 新闻稿（2025-06-23）：「launched by Google in April and with growing support from more than 100 leading technology companies.」
- A2A 博文（2026-08-27）：「It is currently backed by over 150 organizations」。
日期不同、数字不同，按各自原文记录。

### 冲突 6 — ACP（Zed）远程传输状态

- `https://agentclientprotocol.com/protocol/v1/transports`：「The protocol currently defines one transport mechanism for agent-client communication: stdio … A remote transport based on Streamable HTTP is being specified in the transport RFD.」
- `https://agentclientprotocol.com/get-started/introduction`：「**Remote agents** can be hosted in the cloud or on separate infrastructure, communicating over HTTP or WebSocket」（附注「Full support for remote agents is a work in progress.」）。
- `https://agentclientprotocol.com/announcements/acp-v2-preview`（2026-11-20）：「Remote transports aren't [in this Preview]」。

### 冲突 7 — ACP（Zed）归属

- `https://zed.dev/acp`：「Created by Zed, grown by a community of editors and agents.」
- `https://agentclientprotocol.com/community/governance`：「ACP is jointly governed by Zed and JetBrains … while working toward transitioning to an independent foundation.」

### 冲突 8 — IBM ACP / BeeAI 捐赠时间线

- LF AI & Data 博文（发布 2025-08-29，页面标 Last updated: 2025-09-04）：「IBM Research launched the Agent Communication Protocol (ACP) in March 2025 … Later that month, the BeeAI project—and with it, ACP—was donated to the Linux Foundation」。
- `https://research.ibm.com/projects/agent-communication-protocol` 列出的带日期资源为 2025-03-14、2025-05-08、2025-05-28、2025-06-13——该页自身的资源时间线并未显示 2025 年 3 月的 LF 捐赠。
- 归档日期：GitHub 横幅「This repository was archived by the owner on Aug 27, 2025」vs. LF 博文日期 2025-08-29。

### 冲突 9 — Qoder CLI 的 ACP 面：文档声明 vs 本机实测

- **官方文档**（`https://docs.qoder.com/cli/acp`）：「`--acp` — Start as an ACP server for integration via standard input/output by clients implementing the ACP protocol, such as Zed.」；启动命令写作 `qoder --acp`（可执行名 `qoder`）。
- **本机实测**（`qodercli` 1.1.108，2026-12-09）：`--help` 输出中**没有** `--acp`；但 `qodercli --acp` 被接受（对照：未知选项以退出码 1 被拒），且对 `initialize` 请求返回合法的 ACP v1 响应；可执行名是 `qodercli` 而非 `qoder`。
两侧均记录，不调和。**这条冲突是本特性把探测形态从「声明面读取」改为「静态标记扫描」的直接依据**：声明面读取会漏掉一个真实存在的协议面。

### 冲突 10 — Qoder CLI 的 ACP 文档链接目标

- `https://docs.qoder.com/cli/acp` 把 ACP 文档链向 `https://agentclientprotocol.com/overview/introduction`。
- 实际抓取到的规范页是 `https://agentclientprotocol.com/get-started/introduction`（介绍）与 `https://agentclientprotocol.com/protocol/v1/overview`（协议总览）。
路径漂移，如实记录。

### 冲突 11 — Copilot CLI 的 server 模式措辞

- `--remote` 行：「The flag remains supported for legacy SDK server startup with `--server` or `--headless`.」
- `--plugin-dir` 行：agents「are available in server-mode (`--server`) sessions as well as interactive and `-p` sessions.」
两行都没有在选项表中记载 `--server` / `--headless` 本身；未抓取到专门的 server 模式文档。

---

## 来源清单

### A2A

1. https://a2a-protocol.org/latest/specification/ — Agent2Agent (A2A) Protocol Specification — published/updated: 来源未标注日期（标 Latest Released Version 1.0.0） — accessed 2026-12-09
2. https://a2a-protocol.org/v0.3.0/specification/ — A2A Protocol Official Specification (v0.3.0) — 来源未标注日期 — accessed 2026-12-09
3. https://a2a-protocol.org/latest/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/ — 2026-03-12 — accessed 2026-12-09
4. https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ — 2026-08-27 — accessed 2026-12-09
5. https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents — 2025-06-23 — accessed 2026-12-09

### ACP（Agent Client Protocol）

6. https://agentclientprotocol.com/llms.txt — 文档索引 — 来源未标注日期 — accessed 2026-12-09
7. https://agentclientprotocol.com/protocol/v1/overview — 来源未标注日期 — accessed 2026-12-09
8. https://agentclientprotocol.com/protocol/v1/transports — 来源未标注日期 — accessed 2026-12-09
9. https://agentclientprotocol.com/protocol/v1/initialization — 来源未标注日期 — accessed 2026-12-09
10. https://agentclientprotocol.com/protocol/v1/prompt-turn — 来源未标注日期 — accessed 2026-12-09
11. https://agentclientprotocol.com/protocol/v1/content — 来源未标注日期 — accessed 2026-12-09
12. https://agentclientprotocol.com/protocol/v1/tool-calls — 来源未标注日期 — accessed 2026-12-09
13. https://agentclientprotocol.com/protocol/v1/cancellation — 来源未标注日期 — accessed 2026-12-09
14. https://agentclientprotocol.com/protocol/v1/authentication — 来源未标注日期 — accessed 2026-12-09
15. https://agentclientprotocol.com/get-started/introduction — 来源未标注日期 — accessed 2026-12-09
16. https://agentclientprotocol.com/get-started/related-protocols — 来源未标注日期 — accessed 2026-12-09
17. https://agentclientprotocol.com/community/governance — 来源未标注日期 — accessed 2026-12-09
18. https://agentclientprotocol.com/announcements/acp-v2-preview — 2026-11-20 — accessed 2026-12-09
19. https://zed.dev/acp — 来源未标注日期（列出 2025-08-27 … 2025-10-16 的带日期博文） — accessed 2026-12-09

### ACP（Agent Communication Protocol，IBM / BeeAI）

20. https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/ — 2025-08-29（Last updated: 2025-09-04） — accessed 2026-12-09
21. https://github.com/i-am-bee/acp — 仓库于 2025-08-27 归档 — accessed 2026-12-09
22. https://research.ibm.com/projects/agent-communication-protocol — 来源未标注日期 — accessed 2026-12-09
23. https://agentcommunicationprotocol.dev/core-concepts/agent-run-lifecycle — 来源未标注日期 — accessed 2026-12-09

### 其它协议

24. https://agentnetworkprotocol.com/en/specs/ — ANP 技术规范 — 来源未标注日期（页脚 © 2024） — accessed 2026-12-09
25. https://docs.ag-ui.com/spec/1.0 — AG-UI 1.0 行为规范 — 来源未标注日期 — accessed 2026-12-09

### 宿主 agent CLI

26. https://code.claude.com/docs/en/headless — 来源未标注日期 — accessed 2026-12-09
27. https://code.claude.com/docs/en/cli-reference — 来源未标注日期 — accessed 2026-12-09
28. https://code.claude.com/docs/en/agent-sdk/overview — 来源未标注日期 — accessed 2026-12-09
29. https://openai.com/index/unlocking-the-codex-harness/ — 2026-02-04 — accessed 2026-12-09
30. https://github.com/openai/codex — 来源未标注日期 — accessed 2026-12-09
31. https://opencode.ai/docs/llms.txt — 来源未标注日期 — accessed 2026-12-09
32. https://opencode.ai/docs/cli/ — 来源未标注日期 — accessed 2026-12-09
33. https://opencode.ai/docs/cli/commands/ — 来源未标注日期 — accessed 2026-12-09
34. https://opencode.ai/docs/cli/acp/ — 来源未标注日期 — accessed 2026-12-09
35. https://opencode.ai/docs/build/api/ — 来源未标注日期 — accessed 2026-12-09
36. https://opencode.ai/docs/build/sdk/ — 来源未标注日期 — accessed 2026-12-09
37. https://hermesagent.com/docs/reference/cli-commands — 来源未标注日期 — accessed 2026-12-09
38. https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference — 来源未标注日期 — accessed 2026-12-09
39. https://docs.qoder.com/cli/working-modes — 来源未标注日期 — accessed 2026-12-09
40. https://docs.qoder.com/cli/cli-reference — 来源未标注日期 — accessed 2026-12-09
41. https://docs.qoder.com/cli/acp — 来源未标注日期 — accessed 2026-12-09
42. https://docs.qoder.com/cli/sdk/quick-start — 来源未标注日期 — accessed 2026-12-09
43. https://docs.qoder.com/cli/commands — 来源未标注日期 — accessed 2026-12-09

### 抓取失败（记录，不作为证据）

- `https://learn.chatgpt.com/docs/codex/cli`（超时）
- `https://learn.chatgpt.com/docs/non-interactive-mode`（超时）
- `https://learn.chatgpt.com/docs/app-server`（超时）
- `https://developers.openai.com/codex/cli/reference/`（HTTP 403）

### 仅搜索结果摘要、未实际抓取（明确标注，不作为已核实事实）

- `https://github.com/anthropics/claude-code/issues/24594`（`--sdk-url`）
- `https://www.npmjs.com/package/@openai/codex-sdk`（`@openai/codex-sdk` 0.172.0）
- `https://learn.chatgpt.com/docs/app-server`（JSON-RPC 2.0，`jsonrpc` 头在线上省略）

---

## 其它协议（补充事实记录）

- **ANP（Agent Network Protocol）**：去中心化 agent 网络的分层规范集，含 Technical White Paper、`DID:WBA Method Specification`、Agent Communication Meta-Protocol、Agent Description Protocol、Agent Discovery Protocol、DID-Based End-to-End Encrypted Communication Protocol、DID-Based Message Service Protocol；状态「The ANP technical specifications are under active development.」；许可 MIT。 [source: https://agentnetworkprotocol.com/en/specs/ | published/updated: 来源未标注日期（页脚 © 2024） | accessed: 2026-12-09]
- **AG-UI（Agent User Interaction Protocol）**：「an open protocol that standardizes how agents talk to user-facing applications: one request in, one ordered stream of typed events out」；1.0 规范把结构权威给 schema、行为权威给本文档；传输为「HTTP + SSE, HTTP + Protobuf, and the contract custom bindings must meet」；安全立场「Model output is untrusted input」；规范本身不规定鉴权方案（「cannot enforce these principles at the wire level」）。 [source: https://docs.ag-ui.com/spec/1.0 | published/updated: 来源未标注日期 | accessed: 2026-12-09]

**与本特性的关系**：ANP 与 AG-UI 都不在 `contracts/channel-owner.contract.md` C-009 表一的协议面描述符集内——ANP 的身份层（DID:WBA）与加密消息层超出本地父子进程边的语义；AG-UI 面向 user-facing application，不是 super↔sub 边。两者**只做事实记录**，本特性不为它们建立描述符行；未来若要为其中之一建立通道承载，那是一次 owner 页修订。

**MCP 不在描述符集内**：按 A2A 与 ACP 的官方表述，MCP 是 agent 到工具/资源/上下文的层（A2A 称其为「vertical integration layer」，ACP 称「MCP connects an Agent to tools, resources, and prompts. ACP connects a Client to that Agent.」），不是 super↔sub 通道。本特性不为 MCP 建立描述符行。

**IBM ACP（Agent Communication Protocol）不在描述符集内**：§ Q1.c 调研了它，但 § Q2 的 super↔sub 语义映射只覆盖 A2A 与 ACP（Agent Client Protocol）两种——理由是 IBM ACP 已于 2025-08 归档并并入 A2A（§ Q1.c 的归档与 LF 公告事实），其语义已由 A2A 承接；因此它**不建立描述符行、不做映射行**，本特性对它只做事实记录（`contracts/research.contract.md` C-078）。若将来需要为它单独建行，那是一次 owner 页修订。
