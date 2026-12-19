# Research workflow

Record each stage in the project report. Adapt the workflow to the goal and explain any omissions.

1. **Define the task.** Specify the goal, scope, authorization, deliverables, budget, platform, and stopping conditions.
2. **Study the product.** Identify user tasks, features, versions, public references, and a baseline.
3. **Observe behavior.** Control variables. Record inputs, outputs, states, boundary conditions, and results from repeated trials.
4. **Investigate the technology.** Prioritize official documentation, public source code, and reproducible experiments. Record sources, versions, licenses, and dates.
5. **Propose an architecture.** Map modules, data flows, and interfaces. Distinguish observed facts from hypotheses.
6. **Compare approaches.** Explain the underlying principles and compare plausible implementations. Document trade-offs, risks, costs, and the validation plan.
7. **Implement independently.** Start with the smallest working version and expand incrementally. Include installation and run instructions, pinned dependencies, and tests.
8. **Compare results.** Use the same inputs, environment, and metrics. Keep raw results and discrepancies. Visual similarity alone cannot establish functional equivalence.
9. **Iterate.** Prioritize discrepancies by impact and rerun regression tests after fixes. Limit iteration to three rounds by default. Report blockers if the budget runs out or verification becomes impossible.
10. **Deliver and archive.** Provide the report, project files, tests, evidence index, limitations, and reproduction commands. Review provisional findings before marking them as verified.

## Evidence status

| Status | Meaning |
| --- | --- |
| `observed` | Directly observed behavior |
| `documented` | A source supports the claim |
| `hypothesis` | An inference awaiting verification |
| `verified` | Reproducible experiments support the claim |
| `rejected` | Evidence contradicts the claim |

Cite evidence IDs for each conclusion. Make claims about the original product's internals only when evidence supports them.
