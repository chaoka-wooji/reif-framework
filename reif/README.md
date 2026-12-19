# REIF v1.0

REIF is a modular agent skill for reverse engineering and innovation. This first release provides one [entry point](SKILL.md) and [19 domain modules](references/router.md). Install them together.

## Installation

Copy the entire `reif` folder into the skills directory supported by your host agent, or ask the agent to read `SKILL.md` directly. The installation path depends on the host and its version.

## Example request

> Use REIF in Reconstruction mode at L3 to study a publicly documented procedural animation feature. Specify the behavior first, then independently build and test a working prototype.

## Local storage

Run these commands from the `reif` directory with Python 3.9 or later.

```bash
python3 scripts/reif.py init
python3 scripts/reif.py search animation
python3 scripts/reif.py index
python3 scripts/reif.py validate
```

To choose a different storage directory, put `--root /your/path` before the action. Use the same directory for all four commands and keep it outside the installation directory and repository.

## Scope

The host agent writes persistent records. The script initializes directories, searches and indexes metadata, and checks fields. Research and factual verification require separate work. The [tool registry](references/tools.md) lists candidates. This release includes no third-party tools, models, automated background jobs, or verified product case studies.
