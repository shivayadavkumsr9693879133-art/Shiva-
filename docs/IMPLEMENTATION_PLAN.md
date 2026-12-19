# SHIVA AI — Implementation Plan (Blueprint Lock)

**Locked scope:** Complete SHIVA AI first release.  
**Compute:** Hybrid local + user-approved free cloud APIs.  
**Budget policy:** No mandatory paid plan; paid provider calls and billing disabled by default.

## Delivery strategy

Build one coherent product through vertical slices. The first release scope is complete, but modules are delivered in dependency order. Do not claim the whole product is ready after the first backend scaffold.

## Workstream 0 — Baseline and repository hygiene

- Inspect every current file and current branch state.
- Create a protected working branch for major changes.
- Add CI for Python tests, lint and type checking.
- Add `.gitignore` checks for `.env`, databases, logs, local workspaces and secrets.
- Add architecture decision records (ADRs).
- Record current Core 0.1 behavior and known limitations.
- Run existing tests in a clean environment before refactoring.

**Exit gate:** Clean baseline, repeatable test command, no secrets tracked.

## Workstream 1 — Core platform contracts

- Define Pydantic models for Task, TaskStep, ToolCall, Approval, Evidence, ProviderProfile and MemoryRecord.
- Define typed interfaces for provider, memory, workspace, connector and execution adapters.
- Add versioned REST endpoints and server-sent events/WebSocket event envelope.
- Add local configuration and health reporting.
- Keep current Core 0.1 endpoints compatible or version migrations explicitly.

**Exit gate:** Contract tests, API schema snapshot and backward-compatible migration.

## Workstream 2 — Complete user-facing application shell

- Build Next.js responsive UI for chat, projects, tasks, settings and status.
- Build Tauri 2 desktop shell only after web UI/API contract is stable.
- Add onboarding, local pairing, provider setup, permissions and emergency stop.
- Display backend-derived status only; unavailable features are clearly labelled.

**Exit gate:** UI can create a conversation/project/task, stream events, view logs and recover after refresh.

## Workstream 3 — Provider and Infinity Loop

- Add provider adapters behind a common interface.
- First live adapter: Gemini, optional and configured locally.
- Add OpenAI-compatible adapter only after conformance tests.
- Add local OpenAI-compatible endpoint adapter as optional.
- Maintain a model catalogue with capability metadata and last-verified timestamp.
- Add request timeout, retry budget, rate-limit handling and provider health checks.
- Add per-provider quota fields only when source/API exposes them; otherwise show unknown.
- Add strict free-only policy and cost guard.
- Store API secrets in OS credential vault where possible; encrypted local fallback only with explicit master-secret setup.

**Exit gate:** No-key mode works; valid key works; invalid key fails safely; rate-limit/quota errors are visible; paid route is blocked by default; secret never appears in logs or responses.

## Workstream 4 — Memory and project knowledge

- Separate conversation history from project memory and user-approved long-term memory.
- Add provenance, timestamps, scope and retention policy.
- Add project file indexing with explicit folder allowlist.
- Start with SQLite/FTS; benchmark before adding embeddings or pgvector.
- Add export, retention controls and deletion workflow.

**Exit gate:** Restart persistence, project isolation, export and deletion tests pass.

## Workstream 5 — Agent runtime and task orchestration

- Implement SHIVA-owned task lifecycle: queued, planning, awaiting_approval, running, verifying, completed, failed, blocked, cancelled.
- Add durable task checkpoints and resume after restart.
- Add coordinator and specialist roles with typed input/output contracts.
- Add bounded retries, timeouts, cancellation and loop detection.
- Evaluate LangGraph as an orchestration adapter; retain framework-neutral task records.
- Add approval interrupts and task event stream.

**Exit gate:** A multi-step task can pause for approval, resume, survive restart and produce a trace.

## Workstream 6 — Coding and debugging engine

- Define CodingWorkspace interface for local and isolated workspaces.
- Implement scoped file read/write and terminal operations.
- Evaluate OpenHands SDK behind an adapter; pin version and isolate dependencies.
- Add repository map, project instruction discovery and Git branch/checkpoint support.
- Add test discovery, lint, typecheck, build and test runners.
- Add bug reproduction and repair loop.
- Add read-only reviewer and evidence-based QA report.
- Require approval for dependency installation outside allowlist, destructive shell commands, commits, pushes and deployments.

**Exit gate:** SHIVA completes a previously unseen bounded code task in a test repository, with passing tests and an inspectable diff. Failed tests are reported honestly.

## Workstream 7 — Browser and desktop control

- Browser: Playwright with dedicated browser profile and origin allowlist.
- Desktop: Windows companion paired locally using a one-time pairing code and short-lived token.
- Define separate scopes: screen_read, browser_control, keyboard_input, mouse_input, file_access, terminal_execute.
- Show a visible control indicator while computer actions are active.
- Add pause/stop, action log, screenshot redaction and approval prompts.
- Do not expose a general remote-control port to the public internet.
- Never treat browser MCP as a security boundary; enforce permissions in SHIVA and OS/workspace layer.

**Exit gate:** Browser test workflow passes; desktop companion can pair, perform an approved harmless action, deny an unapproved action and stop immediately.

## Workstream 8 — Voice and multimodal

- Define STT, TTS and image-input provider interfaces.
- Start with push-to-talk; add wake-word only after privacy and false-trigger evaluation.
- Stream partial transcripts and support interruption.
- Require explicit permission for microphone/camera/screen capture.
- Keep large media processing optional and remote only with consent.

**Exit gate:** User can speak, inspect transcript, receive spoken response and revoke microphone permission.

## Workstream 9 — Skills, MCP and integrations

- Define skill manifest with name, version, triggers, tools, permissions and tests.
- Add MCP client with connector isolation and per-tool scopes.
- Add marketplace catalogue as metadata first; installation requires review and user approval.
- Add connector health checks and revocation.
- Never auto-install a skill or grant broad scopes from untrusted instructions.

**Exit gate:** A user-approved connector can be added, scoped, tested, disabled and removed with audit records.

## Workstream 10 — Security, packaging and release

- Threat model prompt injection, malicious repositories, tool output, connector supply chain, secrets and remote-control abuse.
- Add secret scanning, dependency audit and permission-denial tests.
- Add Windows installer and signed build when release infrastructure is available.
- Add backup/restore, data export, crash recovery and update/rollback.
- Document all network destinations and data-sharing behavior.
- Run clean-install acceptance suite on Windows.

**Exit gate:** Release checklist signed off; known limitations published; no unverified capability marked complete.

## First 10 implementation tickets

1. Baseline CI, lint, formatting and secret scan.
2. Add typed core contracts and task status enum.
3. Add task persistence and task event stream.
4. Add provider registry and strict free-only policy.
5. Add settings endpoints and safe provider health checks.
6. Add project/workspace registry with folder allowlist.
7. Add approval queue and audit log.
8. Add coding workspace interface and safe command runner.
9. Add UI shell for chat, tasks, projects and settings.
10. Add Playwright browser adapter and first end-to-end workflow.

## Definition of Done

A ticket is done only when code exists, tests run, outputs are inspected, docs are updated and the UI reports the actual state. A planned feature, stub, mocked response or unchecked command is not a completed feature.
