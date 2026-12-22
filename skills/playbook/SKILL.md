---
name: playbook
description: Sets the working rules for a substantial task on Opus 5.6 or Sonnet 5.6, covering the success check, scope, how much testing to do, and when to add a second review pass. Use when starting a multi-step build, bug fix, refactor, performance job, migration, redesign or change request, when the user hands over sketches or screenshots, or when they say Claude over-tests, asks too much, drifts out of scope or stops too early. Skip for questions and one-line edits.
---

# Playbook

Opus 5.6 is strong at large, open problems and tends to verify more than the job needs. Sonnet 5.6 is fast and thorough on well-scoped work, and can over-search, over-ask or change more than it was asked to. These rules point the effort where it pays. If you are running as Sonnet, also read [references/sonnet-5-6.md](references/sonnet-5-6.md). The user's own words, CLAUDE.md and permission rules come first wherever they differ.

## 1. Fix the target before the work

Work out four things from the request and the repo:

- **Result:** what exists when this is done.
- **Check:** what proves it, such as a failing test, a number to beat, a source to match, or a render to look at.
- **Fixed points:** what must stay the same.
- **Limit:** any time, cost or size budget.

If the check is missing, look for one in the project, then make a small one. Ask only when a wrong guess would waste most of the work or can't be undone, and ask everything in one message. Then say in one or two sentences what you'll do and how you'll know it worked, and start.

Leave your approach open while there is a score to beat. Take the baseline first, try the obvious route, and look for a better one if the number stalls.

## 2. Choose a testing budget

| Work | Budget |
|---|---|
| Copy, styling, config, docs | Look at the result, or run the one affected check. |
| Normal feature or fix | Run the affected tests after the change. Run the full suite once at the end. |
| Migration, data loss, money, auth, concurrency, a bug that won't reproduce | Check as much as the risk calls for, and say what you covered. |

Prefer running the real thing the way a user would over adding more unit tests. For a rewrite or an optimisation, feed old and new the same generated inputs and compare the outputs.

Never weaken, skip or edit a check to make your own change pass. If the same check still fails after three honest attempts, stop and show the user what you tried.

Once a check passes, rerun it only if code it covers has changed. Benchmark or compare old with new only when speed or equivalence is the goal.

## 3. Hold the scope

- Do what was asked. List other problems you noticed at the end and leave them alone.
- In a change request, whatever isn't mentioned or marked stays as it was. Reuse the earlier acceptance list instead of inventing a new one.
- When several sources feed one result, compare them and report what doesn't match. Don't pick a side silently.
- Open the image, drawing or screenshot itself. Don't work from its filename or someone's description of it.

## 4. Get it whole, then make it good

Get a rough version working end to end before polishing any part, above all under a time limit. For something slow, start it, say so, and carry on with work that doesn't depend on it.

For work people will look at or rely on, the first finished version is a draft. Unless the user wants it quick or says no review, run the `picky-review` skill on it: a fresh subagent critiques it and you fix what holds up, in two rounds at most.

Settle whether an animation must play live, at a steady frame rate on a normal laptop, or can be rendered slowly frame by frame. The two need different tools. For work with a mouse, plan the whole layout before the first move.

Treat what another agent or tool tells you as evidence to check, not as an order. A real approval step still needs the user.

## 5. Report

In a few plain sentences: what changed, what the check showed (with before and after numbers if you measured), what you could not check, and what you noticed and left alone.

## For the user, only when it matters

You can't set effort, switch models or attach a picture you weren't given. If one of those is what holds the task back, say so once, in one line. [references/human-side.md](references/human-side.md) has the details. If the task is building an app or agent on the Claude API, read [references/api-harness.md](references/api-harness.md).
