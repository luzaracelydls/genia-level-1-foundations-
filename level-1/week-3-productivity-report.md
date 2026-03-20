# Week 3 Report - Productivity Gains and Risks

## Scope
Compare a manual refactor approach versus a copilot-assisted refactor approach while building and improving a file-processing CLI.

## Refactor Task Used in This Lab
Initial baseline task:
- Read a text file.
- Apply a transformation.
- Write output.

Refactor goals:
- Add operations (`normalize`, `number-lines`, `json-claims`).
- Add metadata output for observability.
- Improve argument parsing and function decomposition.

## Comparison: Manual vs Copilot-Assisted
| Dimension | Manual Refactor | Copilot-Assisted Refactor |
|---|---|---|
| Setup speed | Slower | Faster |
| Boilerplate generation | Manual typing | Generated quickly |
| API recall (argparse, pathlib) | Requires memory/lookups | Suggested inline |
| Consistency of naming | Depends on discipline | Usually consistent, still needs review |
| Bug risk | Logic bugs from repetition | Hallucinated or over-engineered snippets |
| Review effort | Moderate | High if large suggestions are accepted blindly |

## Observed Productivity Gains
- Faster initial scaffold creation (argument parsing, I/O wiring).
- Quicker expansion of repetitive transformations.
- Reduced context switching to documentation for common patterns.

## Observed Risks
- Suggested code may include unnecessary complexity.
- Occasional mismatch with project conventions.
- False confidence: generated code appears correct but can hide edge-case bugs.

## Risk Controls Applied
- Keep transformations deterministic and simple.
- Validate outputs with sample input before accepting changes.
- Prefer small, reviewable suggestions over large auto-generated blocks.
- Keep explicit metadata to inspect behavior after each run.

## Outcome
Copilot-assisted refactor improved development speed for scaffolding and repetitive edits. Manual review remained essential for correctness, clarity, and alignment with project constraints.

## Conclusion
For Level-1 foundations, the most effective strategy is:
1. Use copilot to generate scaffolding and repetitive structure.
2. Manually refine logic, edge cases, and output contracts.
3. Validate with deterministic sample runs before submission.
