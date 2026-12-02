# Agent Skills

This directory contains reusable instructions and workflows for compatible AI agents.

An Agent Skill is a folder whose required entry point is `SKILL.md`. It may also contain supporting references, assets, or scripts. Skills are loaded by compatible clients according to their own discovery and activation behavior.

## Skills in this repository

| Skill | Purpose | Type |
|---|---|---|
| [image-generation](image-generation/SKILL.md) | Plan and refine image-generation tasks | Original |
| [prompt-engineering](prompt-engineering/SKILL.md) | Design structured, model-aware prompts | Original |
| [image-analysis](image-analysis/SKILL.md) | Analyze visual references without inventing details | Original |
| [skill-curation](skill-curation/SKILL.md) | Evaluate and document third-party skills | Original |

## Compatibility

The Agent Skills format is an open format, but discovery paths and supported features vary by client. Consult the documentation for the agent you use before installing a skill.

## Safety

Review a skill before enabling it. In particular, inspect scripts, shell commands, network access, file operations, external dependencies, and requested permissions. A `SKILL.md` file is instructional text, not a security guarantee.

## Adding skills

Follow [CONTRIBUTING.md](../CONTRIBUTING.md). Third-party skills must be clearly attributed and must retain their applicable license notices.
