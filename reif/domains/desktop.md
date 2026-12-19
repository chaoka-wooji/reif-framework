# Desktop applications and system integration

## Scope

Windows, interprocess communication (IPC), files, system permissions.

## Inputs and method

Identify the target version, authorized samples, expected behavior, environment, and acceptance thresholds. Record a baseline first. If the original product is unavailable, flag the missing comparison.

In an authorized environment, test the window lifecycle, IPC errors, and permission denials. Repeat key experiments and retain counterexamples.

## Candidate tools

Electron, Tauri, system logs.

Check availability and versions before use. Do not install tools automatically. If a tool is missing, choose an alternative whose results you can verify.

## Deliverables

Provide a behavior specification, a proposed architecture, experiment records, an independent implementation plan, test results, and unresolved discrepancies.

## Acceptance criteria

Define test data, measurement methods, and thresholds before implementation. Check crash recovery and permission isolation. Record differences across platforms.

Record `pass` or `fail` based on actual results. Mark unexecuted tests `not-run`. Report aesthetic judgments separately.

## Archiving

Link reusable findings to evidence and tests. Record applicable versions, licenses, and failure conditions.
