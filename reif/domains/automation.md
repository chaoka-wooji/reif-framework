# Automation and tool integration

## Scope

Events, queues, idempotency, retries.

## Inputs and method

Identify the target version, authorized samples, expected behavior, environment, and acceptance thresholds. Record a baseline first. If the original product is unavailable, flag the missing comparison.

Simulate duplicate events, timeouts, and partial failures. Inspect side effects after each attempt. Repeat key experiments and retain counterexamples.

## Candidate tools

n8n, MCP, APIs.

Check availability and versions before use. Do not install tools automatically. If a tool is missing, choose an alternative whose results you can verify.

## Deliverables

Provide a behavior specification, a proposed architecture, experiment records, an independent implementation plan, test results, and unresolved discrepancies.

## Acceptance criteria

Define test data, measurement methods, and thresholds before implementation. Verify idempotency, measure recovery rate, and inspect audit logs.

Record `pass` or `fail` based on actual results. Mark unexecuted tests `not-run`. Report aesthetic judgments separately.

## Archiving

Link reusable findings to evidence and tests. Record applicable versions, licenses, and failure conditions.
