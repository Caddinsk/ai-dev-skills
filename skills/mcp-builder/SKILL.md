---
name: mcp-builder
description: End-to-end guide for authoring spec-compliant Model Context Protocol (MCP) servers over stdio/HTTP with strict JSON schemas and safe tool boundaries.
version: 1.0.0
tags: [mcp, model-context-protocol, ai-agents, llm]
---

# MCP Server Builder Skill

Design reliable, secure Model Context Protocol (MCP) servers that work seamlessly with Claude Desktop, Cursor, Antigravity, Windsurf, and Claude Code.

## Protocol Essentials
1. **JSON-RPC 2.0 Framing:** Over stdio, write ONLY valid JSON-RPC messages to `stdout` (one per line). Send all diagnostic logs to `stderr`.
2. **Lifecycle Handshake:** Handle `initialize` (returning `protocolVersion`, `capabilities`, `serverInfo`), ignore notifications without `id`, and support `ping`, `tools/list`, and `tools/call`.
3. **Actionable Tool Schemas:** Give every tool a clear verb-noun name (`memory_search`, `repo_diff`), concise description, and strict JSON Schema (`required`, `enum`, `minimum`/`maximum`).
4. **Defensive Execution:** Validate every argument, enforce path sandboxing and read-only defaults where appropriate, and return structured errors (`isError: true`) rather than crashing the server process.
5. **Automated Protocol Tests:** Test `initialize`, `tools/list`, happy-path `tools/call`, and invalid-argument error responses in CI.
