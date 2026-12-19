# SHIVA AI — Final System Architecture

**Product lock:** SHIVA AI is the single assistant product inside the Infinity World ecosystem.  
**First release target:** Complete SHIVA AI product, delivered in verified vertical slices.  
**Compute policy:** Hybrid local + user-approved free cloud APIs. Paid API calls and billing are disabled by default.

## 1. Product boundary

SHIVA is an independent application and orchestration system. It owns its UI, identity, task state, memory interfaces, provider abstraction, permissions, connector registry, audit trail and verification reports. External projects may be integrated behind adapters, but they are not the product's identity and must remain replaceable.

The first release includes working foundations for:
- Chat and streaming responses
- Voice input/output interfaces
- Projects and file workspace
- Coding, terminal, debugging and test workflows
- Browser automation
- Windows desktop companion and permissioned computer actions
- Model/provider settings and quota visibility
- Conversation and project memory
- Skills, MCP connectors and capability catalogue
- Multi-agent task orchestration
- Task history, approvals, logs and evidence-based completion reports

A module may be shown as available only after its backend capability passes its acceptance tests. Unsupported capabilities must be marked planned or unavailable, never simulated.

## 2. Architectural principles

1. **Own the control plane; reuse replaceable execution components.** SHIVA owns identity, planning state, policy, permissions, memory contracts and UX. Coding/browser/model engines sit behind interfaces.
2. **Modular monolith first.** Keep the first implementation easy to run on an 8 GB Windows laptop. Split services only when measured load or security boundaries require it.
3. **Local-first control, hybrid compute.** The local app owns user consent, secrets, files and approvals. Inference may use an explicitly enabled provider. Heavy isolated jobs may later run on a user-selected remote worker.
4. **Provider-neutral.** No model vendor is hard-coded into task planning, memory or UI.
5. **Fail closed.** Missing credentials, quota exhaustion, uncertain permissions or failed verification stop the relevant action safely.
6. **Evidence over claims.** Every task records tool events, exit codes, test results, changed files and unresolved issues.
7. **Human approval for consequential actions.** Payments, publishing, deletion, account changes, external messages, credential use and unrestricted machine actions require explicit approval.
8. **No mandatory paid service.** The product must support no-key mode and user-provided free-tier keys. Free tiers are subject to provider eligibility, quotas and terms; perpetual free access is not promised.

## 3. Logical architecture

```text
SHIVA Desktop / Web UI
  |  typed API + streaming events
  v
Local SHIVA API (FastAPI)
  |- Identity / local pairing
  |- Conversation & Project Service
  |- Task Orchestrator
  |- Policy / Approval Service
  |- Memory Service
  |- Provider Registry + Model Router
  |- Capability / MCP Registry
  |- Audit & Verification Service
  |
  +--> Agent Runtime
  |      |- Planner / Coordinator
  |      |- Research Agent
  |      |- Developer Agent
  |      |- Debugger Agent
  |      |- Reviewer / QA Agent
  |      |- Browser Agent
  |      |- Computer Agent
  |
  +--> Execution Adapters
  |      |- Safe file workspace
  |      |- Shell workspace (restricted)
  |      |- Coding engine adapter (OpenHands SDK evaluation)
  |      |- Browser adapter (Playwright)
  |      |- Desktop companion adapter (Windows)
  |      |- MCP connector adapter
  |
  +--> Storage
         |- SQLite (initial local default)
         |- Filesystem project workspaces
         |- PostgreSQL + pgvector (optional later)
         |- Encrypted secret store / OS credential vault
  |
  +--> Model Providers
         |- Gemini API (optional)
         |- OpenAI-compatible endpoints (optional)
         |- Other compatible providers (opt-in)
         |- Local model endpoint (optional, hardware-gated)
         |- No-provider / offline mode
```

## 4. Repository layout target

Adopt this layout incrementally; do not perform a risky all-at-once rewrite of the existing Core 0.1 files.

```text
/
|- apps/
|  |- web/                    # Next.js UI
|  |- desktop/                # Tauri 2 shell + Windows companion bridge
|  |- api/                    # FastAPI application entry point (later extraction)
|- src/shiva_ai/
|  |- core/                   # settings, events, errors, contracts
|  |- api/                    # routes and schemas
|  |- agents/                 # planner, coordinator, specialist agents
|  |- runtime/                # task state machine and execution lifecycle
|  |- providers/              # provider adapters and model routing
|  |- memory/                 # conversation, project and retrieval interfaces
|  |- tools/                  # capability registry and tool contracts
|  |- connectors/             # MCP and external integrations
|  |- computer/               # desktop companion protocol and policy
|  |- browser/                # Playwright adapter
|  |- coding/                 # code workspace and coding-engine adapters
|  |- security/               # approvals, secrets, sandbox policy
|  |- observability/          # audit events, traces and task evidence
|- packages/
|  |- contracts/              # shared OpenAPI/JSON schemas and TS types
|- tests/
|  |- unit/
|  |- integration/
|  |- e2e/
|  |- security/
|- docs/
|  |- ARCHITECTURE.md
|  |- IMPLEMENTATION_PLAN.md
|  |- SECURITY_MODEL.md
|- scripts/
|- .env.example
|- pyproject.toml
|- README.md
```

The existing `src/shiva_ai/api.py`, `memory.py`, `provider.py`, `runtime.py`, `safety.py` and `tools.py` remain the starting point. Move code only with tests and a verified migration.

## 5. Technology decisions

| Area | First choice | Boundary / fallback |
|---|---|---|
| Backend | Python 3.11+ / FastAPI | Keep HTTP contracts stable |
| Web UI | Next.js + React + TypeScript + Tailwind | Build only after API contracts are defined |
| Desktop shell | Tauri 2 | Desktop actions exposed only through narrow Rust capabilities |
| Task orchestration | SHIVA-owned task state machine; evaluate LangGraph adapter | Do not make core data model depend on framework-specific graph state |
| Coding execution | OpenHands SDK adapter evaluation | Keep an SHIVA-owned CodingWorkspace interface |
| Browser | Playwright adapter | Browser permissions separate from desktop permissions |
| Model gateway | SHIVA Provider interface; optional LiteLLM adapter | LiteLLM is not required on the 8 GB laptop |
| Connectors | MCP client behind scoped connector interface | No connector receives blanket access |
| Local DB | SQLite | PostgreSQL when concurrency/deployment requires it |
| Retrieval | SQLite/FTS initially | pgvector only after a measured need |
| Cache/queue | In-process bounded queue initially | Redis only when multi-process/background scale requires it |
| Tests | pytest + Playwright | Add language-specific tests per module |
| Telemetry | Structured local logs; opt-in OpenTelemetry later | No silent content telemetry |

## 6. Hybrid compute policy

### Local responsibilities
- UI, local API, project selection, approvals and task state
- Secret handling and provider settings
- Filesystem access through a scoped workspace
- Lightweight indexing, logs and local browser/desktop companion
- Small local models only when detected hardware can run them acceptably

### Cloud responsibilities
- Model inference through a provider the user explicitly enables
- Optional remote isolated coding workers only after separate consent
- Never upload a project, screenshot, file or secret to a provider without the applicable data-sharing permission

### Cost guard
- Default mode: `free_only=true`, `allow_paid=false`
- Missing or exhausted free quota: pause and show the reason
- Never silently switch to a paid model or enable billing
- Display provider, model, request status, quota data when available and uncertainty when provider does not expose quota
- API key entry happens locally; never paste keys into chat, source control, browser logs or model prompts

## 7. Core contracts

Define versioned contracts before adding agents:
- `Task`: id, project_id, goal, status, plan, created_at, updated_at
- `TaskStep`: id, task_id, agent_role, action, status, inputs_ref, outputs_ref
- `ToolCall`: tool_id, validated_args, risk_level, approval_id, timeout, result_ref
- `Approval`: action_summary, scope, requester, decision, expiry, audit_ref
- `Evidence`: command, exit_code, timestamp, stdout_ref, stderr_ref, changed_files, test_summary
- `ProviderProfile`: provider_id, model_id, capabilities, secret_ref, free_only, enabled
- `MemoryRecord`: kind, scope, content_ref, provenance, retention_policy
- `ConnectorGrant`: connector_id, scopes, allowed_actions, expiry, enabled

All public API payloads use explicit schemas and versioning. Secrets never appear in these objects.

## 8. Coding/debugging execution loop

1. Inspect repository and project instructions.
2. Create a task plan and isolated branch/workspace.
3. Reproduce the bug or define acceptance tests.
4. Make the smallest coherent code changes.
5. Run formatter, lint, type checks, unit and integration tests.
6. Run browser/e2e tests when relevant.
7. Request independent review for high-risk changes.
8. Inspect diff, secrets, dependency changes and generated files.
9. Produce evidence-based report.
10. Ask approval before merge, deploy, publish or destructive action.

No automatic commit, push, deployment, payment, or external publication without user-configured permission.

## 9. Agent roles

- Coordinator: owns task state, delegation and final report.
- Researcher: retrieves sources and records citations/provenance.
- Architect: produces plans and interface proposals.
- Developer: edits code inside assigned workspace.
- Debugger: reproduces failures and proposes fixes.
- Reviewer: independent read-only review.
- QA: runs acceptance and regression tests.
- Browser: browser-only scoped actions.
- Computer: desktop-only scoped actions.
- Security: policy checks and secret scanning.

Agents are logical roles first; separate model calls/processes are enabled only when useful. This avoids wasting free quota and RAM on unnecessary parallel agents.

## 10. Release gates

A feature is not complete until:
- Unit and integration tests pass.
- Permission-denial tests pass.
- Failure and interruption behavior is tested.
- Logs contain no secrets.
- UI status reflects backend state.
- Documentation and recovery instructions exist.

The first public/usable release must additionally pass a clean Windows installation test, provider no-key test, provider failure/quota test, browser workflow, desktop pairing/permission test, coding task test and data export/backup test.
