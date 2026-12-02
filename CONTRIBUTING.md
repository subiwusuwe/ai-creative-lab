# Contributing

Thanks for your interest in improving AI Creative Lab.

Contributions may include original articles, tested workflows, corrections, reusable skills, and carefully curated references.

## Before submitting

1. Check whether a similar article, skill, or resource already exists.
2. Prefer primary sources and official documentation.
3. Distinguish personal experience, measured results, and assumptions.
4. Do not claim a workflow was tested unless it was actually tested.
5. For third-party content, verify that redistribution is permitted.

## Adding an Agent Skill

A skill should use this structure:

```text
skill-name/
├── SKILL.md
├── references/   # Optional
├── assets/       # Optional
└── scripts/      # Optional
```

The `SKILL.md` file must begin with YAML frontmatter containing at least:

```yaml
---
name: skill-name
description: Explain what the skill does and when it should be used.
---
```

Keep the `name` lowercase, use letters/numbers/hyphens, and make it match the directory name. Write descriptions that clearly state the task and activation conditions.

## Third-party skills and resources

When adding an existing project, include:

- Project name and canonical source URL
- Original author or maintainer
- License (or clearly state that it is not specified)
- Date checked
- Whether the entry is an unmodified link, a fork, or an adaptation
- Any important dependencies, permissions, or security considerations

Do not copy files from another repository merely because they are publicly visible. Follow the original license and preserve required notices.

## Article guidelines

Articles should include, where relevant:

- Purpose and scope
- Tool/model versions and environment
- Reproduction steps
- Expected result
- Known limitations
- Sources and further reading

Use relative links for files within this repository.

## Pull requests

- Keep each pull request focused.
- Explain what changed and why.
- Include source links for factual claims.
- Test scripts before describing them as working.
- Avoid committing credentials, tokens, private data, or large generated files.

## Style

Use clear Markdown, descriptive headings, concise paragraphs, and code fences for commands or configuration. Prefer accurate, reproducible documentation over promotional claims.
