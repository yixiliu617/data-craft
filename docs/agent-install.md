# Agent install guide

`data-craft` is a skill-style repo. Different coding agents use skills differently, so the most reliable pattern is:

1. Give the agent access to this repo.
2. Tell it to read `SKILL.md`.
3. Tell it to read the chosen theme card in `themes/`.
4. Ask it to generate one self-contained HTML file.

## Claude Code

Install as a Claude Skill:

```bash
git clone https://github.com/yixiliu617/data-craft.git ~/.claude/skills/data-craft
```

Prompt:

```text
Use the data-craft skill.
Build a Trading Floor tearsheet from this CSV.
```

## Claude.ai

Upload the `data-craft/` folder to a Project.

Project instruction:

```text
Use the data-craft skill whenever I ask for a chart, dashboard, tearsheet, briefing, report, or data display. Read SKILL.md and the relevant theme card before generating.
```

## Codex

Keep this repo in your workspace and reference the skill file:

```text
Use C:\Users\Sharo\AI_projects\data-craft\SKILL.md.
Build a Sand Hill chart essay on the AI coding tools market.
Save the result as a self-contained HTML file.
```

## Other coding agents

Use this generic prompt:

```text
Read ./SKILL.md.
Pick the best data-craft theme for this topic.
Read that theme card from ./themes.
Generate one self-contained HTML file with ECharts, inline CSS, inline JS, and a methodology footer.
```

## Important

- For current data, verify figures before generating.
- Label estimates directly in charts and tables.
- Do not mix themes inside one piece.
- Do not give financial advice.
