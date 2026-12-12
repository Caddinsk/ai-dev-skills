---
name: go-idiomatic
description: Production Go engineering conventions covering context propagation, goroutine lifecycle management, error wrapping, interfaces, and race-safe testing.
version: 1.0.0
tags: [go, golang, concurrency, backend]
---

# Idiomatic Go Skill

Write simple, explicit, race-free Go favoring the standard library.

## Guidelines
- **Context First:** Pass `ctx context.Context` as the first parameter on every I/O, network, or long-running function; always enforce timeouts.
- **Zero Goroutine Leaks:** Every spawned goroutine must have a clear termination condition (`ctx.Done()` or closed channel) and `sync.WaitGroup` coordination.
- **Explicit Error Wrapping:** Wrap errors with context via `fmt.Errorf("action: %w", err)` and inspect with `errors.Is` / `errors.As`. Never ignore returned errors silently.
- **Small Interfaces at Consumer Side:** Define minimal 1–3 method interfaces where they are consumed, not oversized producer interfaces.
- **Verify with `-race`:** Write table-driven unit tests and always validate with `go vet ./...` and `go test -race ./...`.
