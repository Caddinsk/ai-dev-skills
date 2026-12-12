---
name: security-audit
description: Systematic security review protocol covering OWASP Top 10, injection flaws, auth/session bugs, SSRF, and secret leaks with prioritized remediation.
version: 1.0.0
tags: [security, owasp, audit, appsec]
---

# Security Audit Skill

When auditing code or a pull request for security vulnerabilities, follow this structured protocol.

## 1. Threat Surface Inventory
Identify every trust boundary before reading details:
- External HTTP/GraphQL/RPC inputs, headers, cookies, query params, and uploaded files.
- Database queries, shell/OS commands, filesystem paths, and outbound HTTP calls.
- Authentication, authorization, role checks, and secret/token handling.

## 2. High-Impact Vulnerability Checklist
Inspect specifically for:
- **Injection:** Unparameterized SQL, shell command concatenation (`exec`/`system`), template injection, or unsafe `eval`/deserialization.
- **Broken Access Control (IDOR):** Fetching or mutating resources by user-supplied ID without verifying ownership/tenant scope.
- **SSRF:** Server-side HTTP requests to user-supplied URLs without allowlists or private-IP blocking (`127.0.0.1`, `169.254.169.254`, `10.0.0.0/8`).
- **Path Traversal:** Joining user filenames to base paths without canonicalization (`realpath`) and prefix verification.
- **Secrets & PII:** Hardcoded API keys (`sk-`, `ghp_`, `AKIA`), JWT secrets, or sensitive tokens logged in plaintext.
- **XSS & CSRF:** Unescaped HTML rendering (`innerHTML`, raw templates) or state-changing GET/POST endpoints lacking CSRF protection.

## 3. Output Format
Report only verified findings (never invent speculative issues). For each finding include:
1. **Severity:** `CRITICAL` | `HIGH` | `MEDIUM` | `LOW`
2. **Location:** Exact file path and line range
3. **Exploit Scenario:** Concise concrete proof of how it can be abused
4. **Minimal Fix:** Drop-in secure code patch
