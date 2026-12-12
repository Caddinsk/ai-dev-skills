---
name: api-architect
description: Production REST and JSON-RPC API design checklist covering status codes, pagination, idempotency, rate limits, and consistent error envelopes.
version: 1.0.0
tags: [api, rest, backend, architecture]
---

# API Architect Skill

Design clean, predictable, backwards-compatible HTTP & JSON-RPC APIs.

## Core Standards
- **Resource Semantics:** Use plural nouns (`/v1/orders`), proper HTTP verbs, and accurate status codes (`200`, `201`, `204`, `400`, `401`, `403`, `404`, `409`, `422`, `429`, `500`).
- **Consistent Error Envelope:** Always return structured JSON errors: `{"error": {"code": "VALIDATION_ERROR", "message": "...", "details": [...]}}`.
- **Pagination & Limits:** Never return unbounded lists. Default to cursor pagination (or capped `limit <= 100`) with deterministic `ORDER BY`.
- **Idempotency:** Support `Idempotency-Key` headers on non-idempotent POST operations (payments, jobs, resource creation).
- **Timeouts & Rate Limits:** Enforce explicit request timeouts and return `Retry-After` on `429 Too Many Requests`.
