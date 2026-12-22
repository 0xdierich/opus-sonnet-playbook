---
name: playbook
description: Applies Anthropic's working advice for Opus 5.6 and Sonnet 5.6 as 30 numbered points covering the success check, scope, questions, testing, research, review and the final report. Use when starting a multi-step build, bug fix, refactor, performance job, migration, research task, redesign or change request, when the user hands over sketches or screenshots, when they say Claude over-tests, asks too much, drifts out of scope or stops too early, or when they ask how to get more out of Opus or Sonnet. Skip for one-line edits.
argument-hint: "[the job, or a question about the points]"
---

# Playbook

Numbers in brackets are points in [references/points.md](references/points.md). Open that file only if the user asks about a point, wants the list or asks how to work better with Claude.

**Read one more file now, for the model you're running as:**

- Opus 5.6: [references/opus-5-6.md](references/opus-5-6.md)
- Sonnet 5.6: [references/sonnet-5-6.md](references/sonnet-5-6.md), its first section
- Another model, or you can't tell: neither. Use this page alone.

The user's own words, `CLAUDE.md` and permission rules win wherever they differ from this.

## Before you start

- **Find the check** (6). A failing test, a number to reach, a source to match, a render to look at. If there is none, make a small one.
- **Find the edges** (7, 12). What must stay the same? In a change request, that is everything the user didn't mention or mark.
- **Open the sources themselves** (8, 9), pictures included. Note where they disagree.
- **Say the plan** (16) in a sentence or two, with what will prove it worked. Then start.

## While you work

- **Decide and carry on** (17). Take the sensible option and say what you chose. Ask only before something risky or hard to undo, and ask everything at once.
- **Do only what was asked** (18). A question gets an answer and no edits. Keep other ideas for the end.
- **Match testing to risk** (19).

  | Work | Enough |
  |---|---|
  | Copy, styling, config, docs | Look at the result, or run the one affected check |
  | Normal feature or fix | Affected tests after the change, the full suite once at the end |
  | Migration, data, money, auth, concurrency, a bug that won't reproduce | As much as the risk needs. Say what you covered |

- **Measure first** (20) when the job is speed. Keep a change only if it's clearly faster and the tests pass.
- **Run the real thing** (21) the way a user would. For a replacement, compare old and new on the same inputs.
- **Never bend the check** (22). No weakened or skipped tests. After three failed rounds, stop and show the user what you tried.
- **Search just enough** (24). A few narrow searches, then write once each part has a good source. This isn't a limit on reading code.
- **Work out the numbers** (26) step by step or with a tool before you state them.
- **Give a short update** (16) at a new stage, a change of plan or a slow step.

## Before you hand over

- **Fresh critic** (28). If people will look at the work or rely on it, run the `picky-review` skill, two rounds at most. Skip it for small fixes, or when the user wants it quick or says no review. If that skill isn't installed, give a fresh subagent only the request, the work and its sources, and ask for up to five problems with evidence. If you can't start one, check it yourself and tell the user the review wasn't independent.
- **Report all of it** (29): what changed, what the check showed, what failed, what you assumed, what you didn't test, and what you noticed and left alone.
- **Repeat mistake?** (30) Suggest one test, lint rule or `REVIEW.md` line. Let the user decide.

## The user's part

You can't set effort, switch models, attach a missing picture or add deny rules. If one of those is what holds the job back, say so once, in one line. [references/human-side.md](references/human-side.md) has the wording.

If the job is an app or agent built on the Claude API, read [references/api-harness.md](references/api-harness.md).
