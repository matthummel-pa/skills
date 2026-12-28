# Skills

Claude Code skills for WordPress and web work, by [Matt Hummel](https://matthummel.com). Each one is a single `SKILL.md` you can copy on its own.

| Skill | What it does |
| --- | --- |
| [`seo-improvement`](skills/seo-improvement/SKILL.md) | Audits a WordPress site's SEO from evidence, then fixes it in small stages. No invented proof. |
| [`doc-references`](skills/doc-references/SKILL.md) | Has Claude check the official docs before it writes the code. |
| [`token-discipline`](skills/token-discipline/SKILL.md) | Spend fewer credits per coding session. |
| [`wp-code-review`](skills/wp-code-review/SKILL.md) | Reviews a branch, diff or PR against the WordPress Developer Handbook. |
| [`wp-content-writing-rules`](skills/wp-content-writing-rules/SKILL.md) | Keyword research, structure, readability and copy editing for posts and pages. |

## Install one skill

```bash
git clone https://github.com/matthummel-pa/skills.git
mkdir -p ~/.claude/skills
cp -r skills/skills/token-discipline ~/.claude/skills/
```

Swap in any skill name from the table. Copying does not add hooks or auto-updates. Read a skill before you install it, as you would any script.

## Related

The full setup (rules, commands and deploy kit) is in the [AI dev standards playbook](https://github.com/matthummel-pa/ai-dev-standards-playbook).

## License

[MIT](LICENSE)
