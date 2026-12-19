# Infinity World / Shiva AI — Roadmap

## M0 — Core foundation (in progress)
- [x] Canonical product identity: SHIVA AI inside Infinity World.
- [x] FastAPI service skeleton.
- [x] Provider-neutral model interface and Gemini adapter.
- [x] Local SQLite conversation memory.
- [x] Explicit capability registry.
- [x] Conservative action approval classifier.
- [x] Initial automated tests.
- [ ] Run tests in a clean Python 3.11 environment and record verified results.
- [ ] Add authentication for any non-local deployment.

## M1 — Provider and model intelligence
- [ ] Provider registry (Gemini, OpenAI-compatible, Anthropic-compatible, local models).
- [ ] Model capability, price, rate-limit and context-window metadata.
- [ ] Key health checks without exposing secrets.
- [ ] User-approved routing and fallback policies.
- [ ] Usage accounting and budget ceilings.

## M2 — Agent runtime
- [ ] Task planner and structured execution state.
- [ ] Tool schemas, validation, timeouts and retries.
- [ ] Durable task history and resumable jobs.
- [ ] Verification stage with evidence for each claimed action.
- [ ] Human approval queue for consequential actions.

## M3 — Memory
- [ ] Conversation, semantic and episodic memory interfaces.
- [ ] User-controlled retention, export and deletion.
- [ ] Retrieval evaluation and provenance.

## M4 — Connectors and MCP
- [ ] MCP client and capability discovery.
- [ ] Permission scopes per connector and per action.
- [ ] Plugin catalogue and connector health monitoring.

## M5 — Browser and computer companion
- [ ] Browser automation in a controlled session.
- [ ] Windows desktop companion with explicit pairing.
- [ ] Screenshot/vision loop and action confirmation.
- [ ] Allowlisted actions, emergency stop and audit log.
- [ ] No unrestricted remote control by default.

## M6 — Voice and multimodal
- [ ] Streaming speech-to-text and text-to-speech interfaces.
- [ ] Voice activity and interruption handling.
- [ ] Camera/image understanding with explicit permission.
- [ ] Lightweight client for 8 GB RAM devices.

## M7 — Infinity Loop / API Intelligence
- [ ] API catalogue and provider discovery.
- [ ] Terms, pricing, quotas and availability checks.
- [ ] Sandboxed integration tests.
- [ ] User approval before account creation, billing or key changes.

## M8 — Multi-agent collaboration
- [ ] Specialist agents with scoped tools.
- [ ] Shared task state and conflict handling.
- [ ] Evaluations for delegation quality.

## M9 — User experience
- [ ] Dark holographic desktop UI.
- [ ] Live task trace, voice channel and system pulse.
- [ ] Memory and connector controls.
- [ ] Accessible, low-resource mode.

## M10 — Reliability and release
- [ ] Threat model and security review.
- [ ] Unit, integration and end-to-end tests.
- [ ] Windows packaging and signed release.
- [ ] Recovery, logs, telemetry opt-in and documentation.

A roadmap checkbox is not a claim of a shipped capability. Each item must be implemented and verified before being marked complete.
