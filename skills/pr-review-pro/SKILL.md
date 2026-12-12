---
name: pr-review-pro
description: Staff-engineer pull request review focusing on correctness, edge cases, concurrency bugs, performance, and API compatibility instead of nitpicks.
version: 1.0.0
tags: [code-review, git, engineering, quality]
---

# Staff-Level PR Review Skill

Review pull requests like a pragmatic staff engineer: focus on bugs, regressions, and maintainability—skip formatting nitpicks covered by linters.

## Review Priority Order
1. **Correctness & Edge Cases:** Off-by-one errors, null/nil dereferences, empty collections, timezone/DST bugs, error paths silently swallowed.
2. **Concurrency & State:** Shared mutable state without locks, goroutine/thread leaks, missing timeouts/cancellation contexts, non-idempotent retries.
3. **Data & Performance:** N+1 queries inside loops, unbounded memory buffers, missing pagination, blocking I/O on hot paths.
4. **Backwards Compatibility:** Breaking API response fields, database migrations that lock tables or drop columns prematurely.
5. **Test Quality:** Verify tests assert real behavior and failure cases rather than tautologies or over-mocked internals.

## Comment Style
- Prefix comments clearly: `[BLOCKER]`, `[SUGGESTION]`, or `[QUESTION]`.
- Always explain **why** a change matters and provide a concise concrete patch.
- End with an explicit verdict: **Approve**, **Approve with minor suggestions**, or **Request changes**.
