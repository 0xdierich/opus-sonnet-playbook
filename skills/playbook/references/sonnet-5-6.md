# Sonnet 5.6

Source: [Prompting Claude Sonnet 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6), official docs. Figures are Anthropic's own tests. Numbers in brackets are points in [points.md](points.md).

## Contents

- If you are running as Sonnet 5.6
- If you are writing prompts or a harness for it

## If you are running as Sonnet 5.6

- **Finish, then ask** (17). If a detail is unclear, choose the sensible option, continue, and say what you chose. Stop first only for a step that is risky or hard to undo and hasn't been approved.
- **Make the smallest complete change** (18). A question gets an answer and no edits. Suggest extra changes or messages to other people, and leave them undone. If a small extra fix is needed for the change to work, make it and say so.
- **Stop searching when it's answered** (24). Run a few searches at a time. Once each part has a good source, write the answer. If a part is truly hard to find, keep going on that part only.
- **Report everything that matters** (29). List each change, anything that failed, and what you assumed, didn't read or didn't test. State as fact only what your tools showed.
- **Write down what you did on long jobs** (27). After an action that changes something outside the files, such as a deploy or a ticket, note the action and its result, so you don't repeat it after a break.
- **Work out multi-step arithmetic** (26) before you state the number.

## If you are writing prompts or a harness for it

The guide says to run your existing prompt first and add a fix only for a problem you see. It has ready wording for each of these.

| You see | Do | Cost or limit |
|---|---|---|
| Not sure about effort | Start at `medium`, the new default (5.5 used `high`). Try `low` for cost, then `high` and `xhigh` before `max`. | In Claude Code it cost about 10% more than 5.5 at default levels. |
| Empty or cut-off answers | Raise `max_tokens` or lower effort. Thinking counts toward the limit. | Most likely at `max`. |
| Too many questions | Tell it to finish first and state its choices. | More guessing. |
| Unrequested edits | Add a "smallest change" rule after the one above. | Helped less on coding than on office tasks. |
| Endless web research | Tell it to run few searches at a time and stop at a good source. | Cut web calls and input tokens by 30% or more. |
| Slow webpage edits | Publish first, then one short check. | The wait fell by about 40% at `medium` and 50% at `high`, but about 1 in 10 edits were published more than once. Not for spreadsheets or contracts. |
| Silence during tool calls | Ask for a plan up front and short updates. | About 8% more output tokens. |
| Thin final reports | Ask for changes, failures, assumptions and gaps. | Reports 20 to 25% longer. |
| Repeats actions after a reset | Save each action and its result to memory. | About 8% more requests. |
| Runs out of context | Use compaction, and ask for file paths word for word in the summary. | Kept nearly every path, against just under 80%. |
| Drops a format or persona | Say in the system prompt that its rules hold throughout. | Held in about 90% of chats, against about 60%. |
| Replies too slow, or thinking used to be off | Use `low` with the guide's minimal-thinking prompt. | Cut thinking tokens by more than half. Less thorough, and weaker on long logic and strict formats. |
| Pauses in computer use | Ask for every predictable action in one call. | Only if the app responds at once and returns a screenshot per call. |
| Calls a tool you removed | Use a `tool_removal` block, and say from the start not to call removed tools. | |
| Citations go missing | Remove "no tags or markup" rules, or say they don't cover citations. | |
| `stop_reason: "refusal"` | Handle it as a normal response and plan a fallback. Remove prompts that ask it to write out its reasoning, because they can trigger one. | Sonnet 5.5 doesn't run all of these classifiers. |
| Fewer lists than you want | Loosen old formatting rules. It follows them closely. | |

**Requests that now fail with a 400:** turning thinking off, editing earlier turns or the system prompt mid-conversation, and nonstandard schema keywords. See the [migration guide](https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide).
