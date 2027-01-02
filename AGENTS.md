# AGENTS.md — `legalese/commons`

Notes for a coding agent working in this repository.

Commons holds **law**: L4 encodings and their sources, under `subjects/`; a new encoding links to its source and leaves the text out, and older ones keep the stored text.
The tools live elsewhere: the L4 language, the `l4` binary and the pipeline in [`legalese/l4-ide`](https://github.com/legalese/l4-ide), scenarios in `legalese/workbench`, and the website in `legalese/legalese.github.io`.
Nothing under `subjects/` depends on them.
The one exception is the `encoding-a-subject` skill in [`.claude/skills/encoding-a-subject/`](.claude/skills/encoding-a-subject/SKILL.md), which says how an encoding is made for this repository.
When you change the skill, raise `version` in [`.claude/.claude-plugin/plugin.json`](.claude/.claude-plugin/plugin.json): people who installed it get your change only then.

**Before you encode anything, read [`ENCODING-GUIDE.md`](ENCODING-GUIDE.md).**
It is the one home for the rules: what to load and which `l4` to check with, seats and seat files, the design defaults, priorities and the requirement ledgers, sources, the folder layout, and how to commit or send a pull request.
This file does not repeat them.
