---
name: debug-root-cause
description: Scientific root-cause debugging loop that prevents shotgun edits—reproduce, isolate, verify hypothesis, apply minimal fix, and lock in a regression test.
version: 1.0.0
tags: [debugging, troubleshooting, testing]
---

# Root-Cause Debugging Skill

Never guess-and-patch blindly. Follow this 5-step scientific loop:

1. **Reproduce Deterministically:** Capture the exact failing input, stack trace, exit code, or minimal failing test before editing production code.
2. **Isolate the Fault Boundary:** Narrow down where expected state diverges from actual state (input parsing, business logic, I/O, or external dependency).
3. **Form a Falsifiable Hypothesis:** State the exact root cause in one sentence and verify it with targeted logs or inspection—not assumptions.
4. **Apply the Minimal Fix:** Fix the root cause cleanly without unrelated refactors or swallowing errors (`try/catch {}`).
5. **Lock In a Regression Test:** Add a focused test that fails before the fix and passes after, then run the full test suite.
