# REIF v1.0

**Adaptive Reverse Engineering & Innovation Framework**

REIF helps an AI agent turn public documentation and authorized samples into testable specifications for how a product behaves. Use it to analyze a design, implement a feature independently, combine ideas from several products, or prototype an original solution.

A single [Skill entry point](reif/SKILL.md) loads the relevant [domain modules](reif/references/router.md) and [research methods](reif/intelligence/) on demand. Version 1.0 includes 19 domains and six methods.

## Quick start

1. Copy the entire [reif/](reif/) directory into your agent's skills directory. Keep the folder name and internal structure intact. If your agent can read files directly, you can also ask it to read `reif/SKILL.md`.
2. Describe the subject, goal, and expected deliverable. Try the example below with an animation you created.
3. If you need persistent storage, run the commands below from the repository root with Python 3.9 or later.

> Use REIF to analyze the pacing of my animation. Identify elements that carry over between shots. List experiments I can reproduce and flag any assumptions that still need testing.

```bash
python3 reif/scripts/reif.py init
python3 reif/scripts/reif.py validate
python3 reif/scripts/reif.py index
python3 reif/scripts/reif.py search animation
```

The script creates local directories, validates metadata, builds an index, and searches records. The host agent conducts the research and saves the results. See the [research workflow](reif/references/core.md), [resource guide](reif/references/resources.md), and [report template](reif/templates/report.md).

## Data and credentials

- REIF stores user data in `~/.reif/v1/` by default. If you set `--root`, choose a private directory outside this repository. Keep profiles, knowledge bases, research evidence, raw samples, and private project assets out of version control.
- Supply keys through your host's credential manager or environment variables. Before committing, check the paths with `git status --short` and review the contents with `git diff --cached`.
- [Git ignore rules](.gitignore) match paths. They cannot detect secrets embedded in source code or documentation, and they do not remove files that Git already tracks.

## License

[Apache License 2.0](LICENSE)
