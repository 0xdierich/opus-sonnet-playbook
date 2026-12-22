# Which Anthropic skill for which job

[github.com/anthropics/skills](https://github.com/anthropics/skills) is Anthropic's public skills repo. This list comes from the `SKILL.md` files there at commit `c82f95b`, 4 December 2026. I read their descriptions and didn't test them.

| Job | Skill | Plugin |
|---|---|---|
| A page or app that doesn't look like a template | `frontend-design` | `example-skills` |
| A complex claude.ai artifact with React and shadcn/ui | `web-artifacts-builder` | `example-skills` |
| Testing a local web app in a browser | `webapp-testing` | `example-skills` |
| Making or improving your own skill | `skill-creator` | `example-skills` |
| Building an MCP server | `mcp-builder` | `example-skills` |
| Building on the Claude API, or moving to a new model | `claude-api` | `claude-api` |
| A poster or other still image, as PNG or PDF | `canvas-design` | `example-skills` |
| Generative art with p5.js | `algorithmic-art` | `example-skills` |
| An animated GIF for Slack | `slack-gif-creator` | `example-skills` |
| A colour and font theme for slides, docs or pages | `theme-factory` | `example-skills` |
| Writing a spec or proposal together, step by step | `doc-coauthoring` | `example-skills` |
| Status reports, newsletters, incident reports | `internal-comms` | `example-skills` |
| Word, PowerPoint, Excel or PDF files | `docx`, `pptx`, `xlsx`, `pdf` | `document-skills` |
| Links to Claude courses and tutorials | `academy-guide` | `academy-guide` |
| Follow-up questions that test an answer | `discernment-nudge` | `discernment-nudge` |

`brand-guidelines` applies Anthropic's own brand, so use it as a model for yours and not as it is.

## Install

```text
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

Each skill's description takes a little context in every session, so add only what you use. Anthropic calls these examples for demonstration and education, and says to test them before relying on them. Each skill has its own licence terms.
