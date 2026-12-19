# Persistent resources

Treat the installation directory as read-only. Store user data separately in `~/.reif/v1/` or a user-selected location. Give each user or workspace a separate root. Do not synchronize automatically or search across users. Initialization works offline.

## Resource directories

| Directory | Contents and rules |
| --- | --- |
| `knowledge/` | Technical principles and design rules. Verified findings require evidence and tests. |
| `tools/` | Actual capabilities, versions, permissions, and alternatives. Recheck availability for each task. |
| `cases/` | Research reports, lessons from failures, and reproduction steps. |
| `evaluation/` | Test specifications, benchmarks, and results. |
| `evidence/` | Source links, authorized screenshots, or experiment logs. Exclude secrets, personal data, and material you lack permission to copy. |
| `assets/` | Independently developed code, templates, and algorithms. Record licenses, dependencies, and tests. |
| `profile/` | Preferences, environments, and quality standards the user explicitly provided or confirmed. Never infer sensitive attributes. |

## Record format

Each JSON metadata record needs these fields.

```text
id, title, summary, tags, status, source_refs, test_refs, version, updated_at, license
```

Store the body in a Markdown file with the same base name or in a separate project directory. Keep relative paths within the user's data root. The indexer scans JSON files in the resource directories as metadata. Keep unrelated JSON files, source code, and private documents outside those directories.

## Reuse and review

- At the start of a task, search by keyword and check each record's version and scope. Treat stale findings as provisional.
- At the end, add new records within the authorized scope. Preserve older versions and failed experiments.
- Assign `verified` only after reviewing the evidence and confirming that the relevant tests passed. The script checks fields. The person or agent conducting the research must assess the underlying claims.
- Keep preferences separate from facts. Propose patches to core rules and domain modules for user review.
- If persistent storage is unavailable, limit reuse to the current task.
