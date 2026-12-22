# Which model for which job

Checked on 22 December 2026. Prices and defaults change, so confirm them in the [models overview](https://platform.claude.com/docs/en/models/overview).

## The four current models

| | Haiku 5.5 | Sonnet 5.6 | Opus 5.6 | Fable 5.2 |
|---|---|---|---|---|
| For | High volume, low latency | Well-scoped coding, agents, office work | Long coding and knowledge work | The hardest reasoning and longest runs |
| Input / output, per million tokens | from $0.10 / $0.50 | $2 / $10 | $4 / $20 | $8 / $40 |
| Speed | Fastest | Fast | Moderate | Moderate |
| Starting effort | `medium` | `medium` | `medium` | `high` |

Sources: [models overview](https://platform.claude.com/docs/en/models/overview), [effort](https://platform.claude.com/docs/en/build-with-claude/effort). All four have a 1M-token context and 128K maximum output.

## By task

**5.6** means a source about the 5.6 models says it. **5.5 only** means it comes from the [November article](https://claude.dev/blog/which-claude-model-should-you-build-with/) about the 5.5 generation, and I found nothing official that confirms it for 5.6. In those rows I swapped in the 5.6 model of the same size, so treat them as a starting guess.

| Task | Start with | Effort | Basis |
|---|---|---|---|
| Not sure | Opus 5.6 | `medium` | 5.6, [docs](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) |
| Long autonomous coding, large refactors | Opus 5.6 | `medium`, then `high` | 5.6, docs |
| Drawings, screenshots, 3D, computer use | Opus 5.6 | `medium` | 5.6, docs and [guide](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) |
| Open problems with a score to beat | Opus 5.6 | `medium` | 5.6, guide |
| Bug fixes and targeted code | Sonnet 5.6 if the job is well scoped, otherwise Opus 5.6 | `medium` | 5.6, but the sources differ (see below) |
| Data analysis, content | Sonnet 5.6 | `medium` | 5.6, docs |
| Fast back-and-forth | Sonnet 5.6, or Opus 5.6 | `low` | 5.6, guide |
| Classification, routing, extraction | Haiku 5.5 | `medium`, `low` if simple | 5.6-era docs |
| Leading many agents, days of unattended work | Fable 5.2 | `high` | 5.6, guide (the author's choice) |
| Multistep deep research | Fable 5.2 | `high` | 5.6-era docs |
| Documents, slides, spreadsheets | Sonnet 5.6 | `medium`, then `high` | 5.6, [launch post](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) for the model, effort docs for the level |
| The same, with a complex financial model or a large pile of sources | Opus 5.6 | `medium` | 5.5 only |
| Long analysis carried through to a finished document or deck | Fable 5.2 | `high` | 5.6-era docs |
| Repeated agent tasks: investigation, review, drafting | Sonnet 5.6 | `medium` | 5.6, launch post for repetitive work such as inboxes and spreadsheets. 5.5 only for the rest |
| Subagents that read logs, search or summarise | Haiku 5.5 or Sonnet 5.6 | default | 5.6-era docs for subagents, 5.5 only for the detail |

**Where the sources disagree**

- **Bug fixes.** The [model docs](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) send them to Sonnet 5.6. The Opus 5.6 guide sends common features and bug fixes to Opus 5.6 at `medium`. I split them by scope: Sonnet when you can say exactly what's wrong, Opus when you can't.
- **Large refactors.** The November article gave them to Fable 5.2. The current docs give them to Opus 5.6, and I followed the docs.

## When a model falls short

From the November article. The docs for 5.6 agree that tuning effort often works better than switching.

1. Give it a way to check itself: a test, a build, a script.
2. Raise effort one level.
3. Move up a model, starting at a lower effort than before.

Compare cost per finished task, not per token.

## Opus 5.6

**Strengths**

- Reads drawings, dense charts and screenshots well, and handles precise mouse work. It finished a 144-piece on-screen jigsaw in 5 of 5 runs, and Opus 5.5 in none. ([guide](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/))
- Builds 3D scenes, simulations and animation through code. ([what's new](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6))
- Finds its own route when there's a score to beat. Its chess engines beat Opus 5.5's in 98 of 100 games. (guide)
- Scores 56% on FrontierCode 2.0 at `medium`, against 31% for Opus 5.5, at a lower cost per run. ([launch post](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6))

**Weaknesses**

- Checks more than some jobs need, so many tasks take longer. (guide)
- Reads more sources than a research task needs, which costs money. (what's new)
- May start work before telling you its plan, and may give time estimates that leave out waiting. (what's new)
- Can stop when another agent objects, even wrongly. (guide)
- Refuses more in biology, cryptography research and LLM pretraining, including some legitimate work. (what's new)
- One early tester saw more false positives in vulnerability detection. (launch post)

## Sonnet 5.6

**Strengths**

- Half the price of Opus 5.6 per token, and faster. (models overview)
- Careful with documents. It found 94% of planted errors in an audit, against 65% for Sonnet 5.5, and got all 1,048 edits right in a slide-deck test. (launch post)
- Fixed 34% more design bugs than Sonnet 5.5. (launch post)
- At `low` effort it often still beats Sonnet 5.5. ([prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6))

**Weaknesses**

- Costs about 10% more than Sonnet 5.5 at default levels in Claude Code. (prompting guide)
- Can ask too much, change more than you asked, or search the web for too long. (prompting guide)
- Can leave details out of its final report, or repeat actions after a context reset. (prompting guide)
- Checks its work less at `low`. (effort docs)
- Thinking can't be turned off. (what's new)
- Refuses more in biology and cryptography research than Sonnet 5.5. ([what's new](https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6))

Nearly all of these figures come from Anthropic's own tests. I haven't repeated them.
