---
name: refactor-clean
description: Behavior-preserving refactoring discipline using characterization tests, small atomic commits, and strict separation from feature changes.
version: 1.0.0
tags: [refactoring, clean-code, architecture]
---

# Safe Refactoring Skill

Refactor only when it measurably improves clarity, modularity, or extensibility—never mix behavioral changes with structural refactors.

## Protocol
1. **Baseline Verification:** Run existing tests first. If coverage around the target code is weak, add characterization tests capturing current behavior before touching implementation.
2. **Small Atomic Steps:** Extract one cohesive function/module at a time, re-running tests after each step.
3. **Eliminate Real Smells Only:** Target duplicated logic, deep nesting (>3 levels), god functions, and hidden side effects. Avoid premature abstractions for code used only once.
4. **Clean Up Dead Code:** Remove unused imports, unreachable branches, and obsolete feature flags once callers migrate.
