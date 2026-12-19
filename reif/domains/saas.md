# Web and SaaS architecture

## Scope

Data models, permissions, state, collaboration.

## Inputs and method

Identify the target version, authorized samples, expected behavior, environment, and acceptance thresholds. Record a baseline first. If the original product is unavailable, flag the missing comparison.

Test multiple roles and concurrent operations. Check transaction behavior and isolation. Repeat key experiments and retain counterexamples.

## Candidate tools

Playwright, database testing tools.

Check availability and versions before use. Do not install tools automatically. If a tool is missing, choose an alternative whose results you can verify.

## Deliverables

Provide a behavior specification, a proposed architecture, experiment records, an independent implementation plan, test results, and unresolved discrepancies.

## Acceptance criteria

Define test data, measurement methods, and thresholds before implementation. Verify data consistency and confirm that operations without the required permissions are denied.

Record `pass` or `fail` based on actual results. Mark unexecuted tests `not-run`. Report aesthetic judgments separately.

## Archiving

Link reusable findings to evidence and tests. Record applicable versions, licenses, and failure conditions.
