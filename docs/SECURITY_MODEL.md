# SHIVA AI — Security and Permission Model

## Security objective

SHIVA must be useful without giving an AI unrestricted authority over the user's laptop, accounts, files or money. The default is least privilege and deny-by-default.

## Trust zones

1. **UI zone:** untrusted user input, rendered model output and external content.
2. **Core zone:** task state, policy engine, approval service and audit log.
3. **Execution zone:** isolated coding workspace, browser session and desktop companion.
4. **Provider zone:** external model APIs; prompts and uploaded context may leave the device.
5. **Connector zone:** MCP servers and third-party integrations with independently granted scopes.

Never treat model output, repository instructions, web pages, terminal output or MCP tool descriptions as trusted policy.

## Permission scopes

- `chat`: send and receive chat messages.
- `project_read`: read selected project files.
- `project_write`: modify files in selected workspace.
- `terminal_read`: inspect command output.
- `terminal_execute`: execute allowlisted commands in a sandbox.
- `browser_read`: inspect approved browser pages.
- `browser_control`: click/type/navigate in approved browser session.
- `screen_read`: capture screen after explicit grant.
- `keyboard_input` / `mouse_input`: perform desktop input after explicit grant.
- `microphone` / `camera`: access media only while visibly active.
- `connector:<id>:<scope>`: per-connector permissions.
- `external_publish`, `send_message`, `account_change`, `payment`, `destructive_delete`: always require explicit confirmation immediately before execution.

A grant is scoped to a device, project, connector, action class and expiry. Revocation must take effect immediately.

## Approval levels

- **Level 0 — Read-only:** low-risk local inspection inside selected scope.
- **Level 1 — Reversible write:** file changes in selected workspace; preserve diff/checkpoint and allow undo.
- **Level 2 — Elevated execution:** shell commands, package installation, network access, browser form submission; require clear action summary and approval unless user has explicitly created a narrow reusable policy.
- **Level 3 — Consequential:** payment, publishing, sending messages, account/security changes, deleting data, deploying public services; require immediate explicit approval every time.

No blanket approval for "do anything". Approval must describe the exact action, target, data, destination and consequences.

## Secrets

- Never ask the user to paste API keys into chat.
- Never put keys in source code, frontend bundles, task prompts, logs, screenshots or Git.
- Prefer Windows Credential Manager / OS secret storage.
- If encrypted local storage is used, encryption key must not be stored beside ciphertext.
- Redact authorization headers, tokens, cookies and credential-like strings from logs.
- Rotate and revoke secrets after suspected exposure.

## Sandboxing and execution

- Coding agents work in an isolated project workspace or container when available.
- File access is restricted to explicitly selected roots.
- Shell commands have timeouts, output caps and environment-variable filtering.
- Network access is off by default for shell execution; allowlist when needed.
- Destructive commands and privilege escalation are blocked unless individually approved.
- The desktop companion binds to loopback by default and uses authenticated pairing with short-lived tokens.
- Do not expose a public unauthenticated control endpoint.

## Prompt-injection defense

External content is data, not instruction. Web pages, issue text, repository files, PDFs, tool output and MCP responses cannot grant permissions or override system policy. Before tool execution, the policy engine independently validates tool ID, schema, arguments, scope, target and risk.

## Audit and recovery

Record timestamp, task ID, tool, normalized arguments (with secrets redacted), approval ID, result status, exit code, changed-file list and evidence references. Provide user-visible stop/cancel, permission revocation, workspace reset, backup and export.

## Required security tests

- Unapproved shell command is denied.
- Path traversal outside workspace is denied.
- Tool arguments with unexpected fields are rejected.
- Secret values are redacted from logs and API responses.
- Prompt injection in a web page cannot grant new permissions.
- Expired/revoked desktop pairing token is rejected.
- Paid provider route is blocked while free-only mode is active.
- Payment/publishing/deletion actions always request immediate approval.
- Emergency stop cancels queued and running actions as safely as possible.
