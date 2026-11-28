# Client adapters

Checked against official documentation on 2026-11-28. Packaging is portable; this does not claim an end-to-end run in every product or model.

| Client | Project location | Integration |
|---|---|---|
| Claude Code | `.claude/skills/bezhaev-megaai-skills/` | Native SKILL.md discovery |
| Cursor | `.cursor/skills/bezhaev-megaai-skills/` | Native SKILL.md discovery |
| Codex | `.agents/skills/bezhaev-megaai-skills/` | Native SKILL.md discovery |
| Kimi Code | `.agents/skills/bezhaev-megaai-skills/` | Native SKILL.md discovery |
| Grok | `.ai-skills/grok/bezhaev-megaai-skills/` | Portable explicit read; no assertion of native discovery |
| DeepSeek Harness | `.ai-skills/deepseek/bezhaev-megaai-skills/` | Portable explicit read; depends on the installed harness |

For the last two: ask the coding agent to open the installed `SKILL.md`, then follow its catalog and relevant guides. In a chat-only model without local tools, upload the required Markdown guides for advice; executing Blender still needs a local agent or user. Never pretend the model alone supplies local computer access.

Official references: [Claude Code](https://code.claude.com/docs/en/skills), [Cursor](https://cursor.com/docs/skills), [Codex](https://learn.chatgpt.com/docs/build-skills), [Kimi Code](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills.html).
