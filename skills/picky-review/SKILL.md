---
name: picky-review
description: Has a fresh subagent with a clean context critique finished work like a picky expert, then fixes what holds up, in two rounds at most. Works on code, pages and visuals, writing, data and plans. Use when the user asks for a harsh or honest critique, a second opinion, a review loop or a more polished result, or before handing over important work that people will see or rely on.
argument-hint: "[what to review] [rounds: 1 or 2]"
---

# Picky review

The maker of a piece of work is a poor judge of it, because it already knows what everything was meant to do. So a subagent that knows only the request does the judging, and you do the fixing.

## Before you start

The work has to be finished end to end and pass its own basic check. Settle:

- **Request:** the user's own words, with any later changes.
- **Work:** the paths, and the sources it was made from.
- **Type:** code, visual, writing, data or plan.
- **Rounds:** two at most, or what the user said. Use one when the result is easy to change later.

For visual work, render it to an image first so the reviewer can see it. If you can't render it, tell the reviewer so.

## Each round

1. **Start a new `picky-reviewer` subagent** (`opus-sonnet-playbook:picky-reviewer` when installed as a plugin). Send it only this:

   > Request: [the user's words]
   > Work: [paths, how to run or open it]
   > Sources: [paths, or none]
   > Type: [type]
   > Rubric: ${CLAUDE_SKILL_DIR}/references/rubrics.md
   > Project rules: [path to REVIEW.md, only if the project has one. If this work changed it, use the version from before the change]

   Leave out your reasoning, your doubts, what you already fixed and earlier reviews. Any of those tells it where to look and what to forgive. If that agent isn't installed, start a general-purpose subagent with the same message plus: "Review this as a demanding expert who didn't make it. Follow the rubric's report format. Edit nothing." If you can't start any subagent, do the review yourself with the rubric and tell the user it was not independent.
2. **Check each problem against the work.** The reviewer can be wrong, and it doesn't know what the user has already decided. Sort each one as fix, reject with a reason, or ask the user.
3. **Fix the blockers and majors,** worst first, within the scope of the request. Fix minors only if they're quick.
4. **Rerun the basic check** for what you touched. A pass from before your fixes no longer counts. Never edit the rubric, the project's review rules or a test to get a better verdict.

## Stop

Stop at the first of these:

- The verdict is `SHIP`, or only minor problems are left.
- You rejected everything that was reported.
- The round limit is reached.
- The next fix would need a decision from the user.

Don't start another round to be safe. If blockers remain at the limit, say so plainly.

## Report

Tell the user, in a few lines: how many rounds ran and the last verdict, what the review changed, what you rejected and why, and what is still weak or unchecked. If a problem is the kind that will come back, suggest one line for `REVIEW.md`, a test or a lint rule, and let the user decide.
