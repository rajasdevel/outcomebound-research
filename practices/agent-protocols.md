---
last_checked: 2026-12-22
volatility: VOLATILE (protocol revisions, preview stages and implementation support change quickly)
sources:
  - https://modelcontextprotocol.io/specification/2026-07-28
  - https://modelcontextprotocol.io/specification/2026-07-28/changelog
  - https://modelcontextprotocol.io/specification/2026-07-28/basic/transports
  - https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
  - https://modelcontextprotocol.io/community/governance
  - https://modelcontextprotocol.io/extensions/overview
  - https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/releases
  - https://tasks.extensions.modelcontextprotocol.io/specification/2026-07-28/tasks
  - https://github.com/modelcontextprotocol/ext-tasks
  - https://github.com/modelcontextprotocol/ext-apps
  - https://agentclientprotocol.com/protocol/v1/overview
  - https://agentclientprotocol.com/announcements/acp-v2-preview
  - https://agentclientprotocol.com/community/governance
  - https://agentclientprotocol.com/get-started/introduction
  - https://agentclientprotocol.com/get-started/clients
  - https://agentclientprotocol.com/get-started/agents
  - https://github.com/agentclientprotocol/agent-client-protocol
  - https://github.com/a2aproject/A2A/blob/main/docs/specification.md
  - https://github.com/a2aproject/A2A/blob/main/GOVERNANCE.md
  - https://api.github.com/repos/a2aproject/A2A/releases
  - https://a2a-protocol.org/latest/topics/agent-discovery/
  - https://a2a-protocol.org/latest/topics/life-of-a-task/
  - https://github.com/orgs/i-am-bee/discussions/5
  - https://github.com/i-am-bee/acp
  - https://aaif.io/projects
  - https://agents.md/
  - https://agentskills.io/home
  - https://agentskills.io/specification
  - https://docs.ag-ui.com/spec/1.0
  - https://docs.ag-ui.com/spec/1.0/basic/versioning
  - https://registry.npmjs.org/@ag-ui/core/latest
  - https://github.com/ag-ui-protocol/ag-ui/discussions/2792
  - https://a2ui.org/roadmap/
  - https://spec.openapis.org/oas/latest.html
  - https://json-schema.org/specification
  - https://github.com/open-telemetry/semantic-conventions-genai
  - https://github.com/agent-network-protocol/AgentNetworkProtocol
  - https://webmachinelearning.github.io/webmcp/
  - https://developer.chrome.com/docs/ai/webmcp
  - https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/
  - https://ap2-protocol.org/ap2/specification/
  - https://github.com/Universal-Commerce-Protocol/ucp
  - https://github.com/x402-foundation/x402/blob/main/specs/x402-specification-v2.md
  - https://x402.org/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-ai-agents-and-applications/
---

# Agent protocols and shared formats

Which contract connects which parts of an agent system, what version and governance each one has,
and what a declared protocol does not establish. A protocol can describe a request, a capability
or a task state. It does not by itself grant permission to act or prove that two products work
together ([agent-authorization.md](agent-authorization.md) covers permission). This compares
published contracts; no conformance test or client installation was run.

All sources were read on 2026-12-22 [as-of 2026-12-22]. **S** marks a specification from a
standards or foundation project. **L** marks vendor or project documentation. The class describes
the source, not the maturity of an implementation.

## The boundaries

| Connection | Contract | What it carries |
| --- | --- | --- |
| Editor or client to coding agent | ACP (Agent Client Protocol) | Sessions, prompts, progress and permission requests |
| Application to tools and context | MCP (Model Context Protocol) | Tools, resources and prompts |
| Agent to independent agent service | A2A (Agent2Agent) | Messages, tasks and artifacts, without access to the peer's internal tools or memory |
| Agent backend to application UI | AG-UI | An ordered stream of typed events |

The protocols can be used together: a coding agent can speak ACP to its editor, MCP to its tools
and A2A to a peer (inference from the scopes). AGENTS.md and Agent Skills carry instructions,
JSON Schema describes data and OpenTelemetry describes observations. How harnesses extend one
another through ACP, hooks and SDKs is in
[extension-layers.md](../harnesses/extension-layers.md).

## Release and governance status (VOLATILE)

| Contract | Version or stage read | Governance | Limit | Source |
| --- | --- | --- | --- | --- |
| **MCP** | `2026-07-28`, stable release the same day | Its own maintainer structure with Lead Maintainers holding final say; listed as an Agentic AI Foundation (AAIF) project | A current specification does not show that a client implements it; extensions are optional | S, [releases](https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/releases), [governance](https://modelcontextprotocol.io/community/governance), [AAIF](https://aaif.io/projects) |
| **ACP** (Agent Client Protocol) | Stable wire version 1; v2 moved from Draft to Preview on 2026-11-20 | Interim joint governance by Zed and JetBrains, with an independent foundation as an aim | Protocol, Rust crate and schema artifact versions are separate. Full remote-agent support is work in progress | L, [versions](https://github.com/agentclientprotocol/agent-client-protocol), [v2 Preview](https://agentclientprotocol.com/announcements/acp-v2-preview), [governance](https://agentclientprotocol.com/community/governance), [introduction](https://agentclientprotocol.com/get-started/introduction) |
| **A2A** | Specification 1.0.0 released 2026-03-12; repository release 1.0.1 on 2026-05-28 | A Technical Steering Committee with nine company seats; listed as an AAIF project | Negotiation uses Major.Minor (`1.0`); patch numbers do not affect compatibility | S, [releases](https://api.github.com/repos/a2aproject/A2A/releases), [specification §3.6](https://github.com/a2aproject/A2A/blob/main/docs/specification.md), [governance](https://github.com/a2aproject/A2A/blob/main/GOVERNANCE.md) |
| **Agent Communication Protocol** (IBM/BeeAI, also "ACP") | Merger into A2A announced 2025-08-25; repository archived | Was donated to the Linux Foundation | Historical. It is unrelated to Agent Client Protocol | L, [announcement](https://github.com/orgs/i-am-bee/discussions/5), [repository](https://github.com/i-am-bee/acp) |
| **AGENTS.md** | Plain Markdown with no required fields; no numbered version on the site | AAIF stewardship | The site says the closest file wins; how each harness loads it still differs ([cross-harness.md](../harnesses/cross-harness.md)) | L, [site](https://agents.md/) |
| **Agent Skills** | Open format; folder with `SKILL.md`, required `name` and `description` | Developed first by Anthropic; open to contributions; listed as an AAIF project | `allowed-tools` is marked experimental and support varies | L, [origin](https://agentskills.io/home), [specification](https://agentskills.io/specification), [AAIF](https://aaif.io/projects) |
| **AG-UI** | 1.0 released and frozen 2026-09-18 | The AG-UI project | The protocol version on the wire is `MAJOR.MINOR` ([versioning](https://docs.ag-ui.com/spec/1.0/basic/versioning)); SDK packages number separately (`@ag-ui/core` was at [1.0.6](https://registry.npmjs.org/@ag-ui/core/latest)) | L, [announcement](https://github.com/ag-ui-protocol/ag-ui/discussions/2792), [specification](https://docs.ag-ui.com/spec/1.0) |
| **A2UI** (declarative UI descriptions) | v1.0 marked Current | The A2UI project | A UI data format with renderers, not an agent transport | L, [roadmap](https://a2ui.org/roadmap/) |
| **OpenAPI / JSON Schema** | OpenAPI 3.2.1 (2026-09-10); JSON Schema 2020-12 | OpenAPI Initiative; JSON Schema project | General interface descriptions; no planning, permission or task execution | S, [OpenAPI](https://spec.openapis.org/oas/latest.html), [JSON Schema](https://json-schema.org/specification) |
| **OpenTelemetry GenAI conventions** | Documents marked Development, in their own repository | OpenTelemetry project | Not stable, whatever the stability of other OpenTelemetry signals | S, [repository](https://github.com/open-telemetry/semantic-conventions-genai) |
| **ANP** (Agent Network Protocol) | 1.2 specification set; some parts Draft or candidate | ANP community project | A separate family for identity, discovery and messaging; no adoption evidence read | L, [repository](https://github.com/agent-network-protocol/AgentNetworkProtocol) |

## How the three main protocols work

### Agent Client Protocol

ACP v1 uses JSON-RPC. The client initializes, authenticates if required, creates or loads a
session and sends a prompt. The agent reports through `session/update`, can ask for permission and
can use optional client file and terminal methods. `session/cancel` interrupts. L,
[v1 overview](https://agentclientprotocol.com/protocol/v1/overview). The Preview of v2 changes
this shape: a prompt response acknowledges the prompt instead of ending the turn, and state
updates name background work. L,
[v2 Preview](https://agentclientprotocol.com/announcements/acp-v2-preview).

The project lists Zed and JetBrains among clients, and Gemini CLI and adapters for Claude Agent
and Codex CLI among agents. A listing does not establish which optional features work. L,
[clients](https://agentclientprotocol.com/get-started/clients),
[agents](https://agentclientprotocol.com/get-started/agents).

### Model Context Protocol

MCP uses JSON-RPC 2.0 over two standard transports: **stdio** for a client-launched process and
**Streamable HTTP**, where the client POSTs each message to one endpoint and gets back either
plain JSON or an event stream scoped to that request. The older HTTP+SSE transport is deprecated. S,
[transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports),
[changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

The `2026-07-28` revision removes the `initialize` handshake and protocol-level sessions. Version
and client capabilities now travel with each request, and servers must implement
`server/discover`. It also removes resumption of a broken response stream, so the client sends the
request again. Roots, Sampling and Logging are deprecated. Examples written for an earlier
revision can therefore describe a different contract. S,
[changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Authorization is optional. The HTTP scheme builds on an OAuth 2.1 Internet-Draft, protected
resource metadata and resource indicators. A stdio implementation should not use it and takes
credentials from the environment. Neither replaces an application's own action permissions. S,
[authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

**Tasks** left the core for an optional extension, `io.modelcontextprotocol/tasks`. A server can
answer a `tools/call` with a task handle that the client polls with `tasks/get`, feeds with
`tasks/update` and stops with `tasks/cancel`. The client declares the extension on each request
and the server alone decides whether to create a task; it must not return one to a client that did
not declare it. S,
[dated specification](https://tasks.extensions.modelcontextprotocol.io/specification/2026-07-28/tasks).
The extension repository marks the `2026-07-28` schema Stable, while the MCP extensions overview
lists Tasks at the stage "Beta, to Core"
([repository](https://github.com/modelcontextprotocol/ext-tasks),
[overview](https://modelcontextprotocol.io/extensions/overview)). A durable handle is not an
exactly-once execution guarantee (inference).

**MCP Apps** is an official extension, `io.modelcontextprotocol/ui`, with specification
`2026-01-26` marked Stable. A server declares `ui://` HTML resources that the host renders in a
mandatory sandboxed iframe and talks to over MCP JSON-RPC. Host support is optional and
negotiated. S/L, [repository](https://github.com/modelcontextprotocol/ext-apps),
[overview](https://modelcontextprotocol.io/extensions/overview).

### Agent2Agent

An **Agent Card** describes a service's identity, capabilities, skills and security requirements.
A server answers a message either with a **Message** or with a **Task**. A Message leaves no further
state to track by itself, but a `contextId` can connect later messages and related tasks to it, so an
exchange without a Task can still have context. A `taskId` names one Task. A Task can stop for input or
authentication and can end completed, failed, canceled or rejected. The bindings are JSON-RPC, gRPC and
HTTP/REST. A client can poll a Task; streaming and push notifications are capabilities that the Agent
Card has to advertise. S,
[specification](https://github.com/a2aproject/A2A/blob/main/docs/specification.md),
[discovery](https://a2a-protocol.org/latest/topics/agent-discovery/),
[task lifecycle](https://a2a-protocol.org/latest/topics/life-of-a-task/).

An Agent Card's skill is a service capability, not an Agent Skills package. Receiving an artifact
does not show that it is correct, approved or safe to execute (inference).

## Browser tools and commerce

**WebMCP** lets a web page expose JavaScript tools to an agent in the browser. The draft of
2026-12-18 is a W3C Community Group report, not a W3C Standard or on the Standards Track. A
`tools` Permissions Policy gates it with the default allowlist `self`, and the draft treats prompt
injection through tool descriptions and outputs as a risk. Chrome offers an origin trial from
Chrome 149 and a local testing flag; that does not establish conformance to the latest draft or
support in other browsers. S/L, [draft](https://webmachinelearning.github.io/webmcp/),
[Chrome](https://developer.chrome.com/docs/ai/webmcp).

Three payment and commerce contracts sit beside the agent protocols and do not replace them.

- **AP2** (Agent Payments Protocol) records intent and authorization in Checkout and Payment
  Mandates. Google donated it to the FIDO Alliance on 2026-04-28; that is not a finished FIDO
  standard. L, [announcement](https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/),
  [specification](https://ap2-protocol.org/ap2/specification/).
- **UCP** (Universal Commerce Protocol) covers discovery and commerce capabilities offered over
  REST, MCP or A2A, and supports AP2 mandates. L,
  [repository](https://github.com/Universal-Commerce-Protocol/ucp).
- **x402** (protocol version 2) defines payment requirements, payloads, verification and
  settlement; client budget management is out of its scope. The Linux Foundation announced the
  x402 Foundation's operational launch, with Coinbase's contribution, on 2026-07-14. S/L,
  [specification](https://github.com/x402-foundation/x402/blob/main/specs/x402-specification-v2.md),
  [announcement](https://x402.org/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-ai-agents-and-applications/).

A settled payment alone does not show that an agent had authority to spend (inference).

## Limits and open questions

No SDK conformance run, interoperability test or adoption study forms part of this document.
Support lists are project claims. A declared capability needs a test with the specific client,
server, transport, authorization setup and versions in use. Recheck when ACP v2 is stabilized,
when MCP publishes its next revision, or before a design depends on an optional feature.
