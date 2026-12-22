# Building on the API with Opus 5.6

Claude Code handles these itself. They matter only for the user's own harness. Check the current docs before relying on a number: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6

- **Agentic coding:** `max_tokens` 128,000, streamed. Thinking counts toward it.
- **Effort:** start at `medium`, and test `low`.
- **Compaction:** allow at least 16,000 tokens, or 64,000 at `xhigh` and `max`. A small limit can return no summary.
- **Waits over five minutes:** compare the 1-hour cache with the default. Its writes cost more.
- **History:** when you send thinking blocks back, leave earlier messages, tools and the system prompt unchanged, or the call returns a 400. Put new instructions in a new message.
- **Structured output:** check `stop_reason` before parsing. `schema_enforcement_failed` means the output may be incomplete.
- **Research agents, not coding:** ask for narrow searches and small tool outputs.
- **Hard approval rules:** enforce them in code. A prompt is no guarantee.
