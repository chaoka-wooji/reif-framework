# Graphics editors and canvas engines

## Scope

Paths, layers, coordinate transforms, undo and redo.

## Inputs and method

Identify the target version, authorized samples, expected behavior, environment, and acceptance thresholds. Record a baseline first. If the original product is unavailable, flag the missing comparison.

At different zoom levels, test coordinate mapping, selection hit testing, Boolean operations, and the history stack. Repeat key experiments and retain counterexamples.

## Candidate tools

Canvas, SVG, Playwright.

Check availability and versions before use. Do not install tools automatically. If a tool is missing, choose an alternative whose results you can verify.

## Deliverables

Provide a behavior specification, a proposed architecture, experiment records, an independent implementation plan, test results, and unresolved discrepancies.

## Acceptance criteria

Define test data, measurement methods, and thresholds before implementation. Measure coordinate error and frame time. Verify that undo consistently restores the previous state.

Record `pass` or `fail` based on actual results. Mark unexecuted tests `not-run`. Report aesthetic judgments separately.

## Archiving

Link reusable findings to evidence and tests. Record applicable versions, licenses, and failure conditions.
