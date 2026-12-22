<p align="center"><img src="assets/banner.png" alt="Send your agent one link. It gets Anthropic's own advice. 30 points for Opus 5.6 and Sonnet 5.6." width="100%"></p>

# Opus 5.6 & Sonnet 5.6 Playbook

**Anthropic has published how to get the most out of its two newest models. This is that advice as 30 points your agent can work by.** Send it the link, and you don't have to read the articles or paste them into every chat.

`Unofficial` · `MIT` · Built for Claude Code. Not made by or affiliated with Anthropic.

## Start with one message

Send this to your agent, with your job on the last line:

```text
Read https://github.com/0xdierich/opus-sonnet-playbook and work by it.
My job: 
```

Want it in every session? Send this instead:

```text
Install https://github.com/0xdierich/opus-sonnet-playbook and work by it from now on.
```

## If you are the agent

The person who sent you here wants you to work by this playbook. Their own words, their project's rules and your permission rules come first.

**To read it,** clone the repo to a temporary folder, or fetch these files in full, not as a summary. You don't need the rest.

1. The rules: `https://raw.githubusercontent.com/0xdierich/opus-sonnet-playbook/main/skills/playbook/SKILL.md`
2. The file for the model you're running as:
   - Opus 5.6: `https://raw.githubusercontent.com/0xdierich/opus-sonnet-playbook/main/skills/playbook/references/opus-5-6.md`
   - Sonnet 5.6: `https://raw.githubusercontent.com/0xdierich/opus-sonnet-playbook/main/skills/playbook/references/sonnet-5-6.md`

Then start the job. Don't recite the points back.

**To install it,** only when asked:

1. Clone the repo to a temporary folder. If any of the names below already exist, ask before replacing them.
2. Copy each folder in `skills/` to `~/.claude/skills/`, and `agents/picky-reviewer.md` to `~/.claude/agents/`.
3. Show the person `CLAUDE.snippet.md` and ask whether to add it to `~/.claude/CLAUDE.md`. A skill loads when a job fits it. Those lines load every time.
4. Tell them it starts in their next session, and that `/playbook` runs it by hand.

## The 30 points

Points marked **You** are yours. The agent can't do them for you. Each one links to the reason and the source.

### Set up once

| | | Who |
|---|---|---|
| 1 | **[Match the model to the job.](skills/playbook/references/points.md#1-match-the-model-to-the-job)** Opus for long, open or visual work. Sonnet for well-scoped fixes, data and documents. | You |
| 2 | **[Start at medium effort.](skills/playbook/references/points.md#2-start-at-medium-effort)** Low for quick work you'll check. Old settings need a new test. | You |
| 3 | **[Clear out old rules.](skills/playbook/references/points.md#3-clear-out-old-rules)** Run `/doctor prompt-audit`, and keep only what Claude can't see in the code. | You |
| 4 | **[Block what you can't undo.](skills/playbook/references/points.md#4-block-what-you-cant-undo)** Use deny rules. A line in `CLAUDE.md` is only a request. | You |

### Hand over the job

| | | Who |
|---|---|---|
| 5 | **[Give it the whole problem.](skills/playbook/references/points.md#5-give-it-the-whole-problem)** Even one that an older model couldn't finish. | You |
| 6 | **[Give it a way to check itself.](skills/playbook/references/points.md#6-give-it-a-way-to-check-itself)** A failing test, a target number, an example of "right". | Both |
| 7 | **[Fix the edges, leave the route open.](skills/playbook/references/points.md#7-fix-the-edges-leave-the-route-open)** Say what must stay the same, not which steps to take. | You |
| 8 | **[Show the picture itself.](skills/playbook/references/points.md#8-show-the-picture-itself)** Attach the sketch or screenshot. Don't describe it. | Both |
| 9 | **[Ask what doesn't match.](skills/playbook/references/points.md#9-ask-what-doesnt-match)** With several sources, have it list where they disagree. | Both |
| 10 | **[Give long jobs a time limit.](skills/playbook/references/points.md#10-give-long-jobs-a-time-limit)** "Aim for about 60 minutes." | You |
| 11 | **[Explain the controls, then let it run.](skills/playbook/references/points.md#11-explain-the-controls-then-let-it-run)** For mouse work, say what each click and drag does. | You |
| 12 | **[Mark up changes.](skills/playbook/references/points.md#12-mark-up-changes)** "Whatever isn't marked stays as it was." | Both |
| 13 | **[Say live or rendered.](skills/playbook/references/points.md#13-say-live-or-rendered)** Animation in a browser and animation in a video need different methods. | You |
| 14 | **[Say how finished it should be.](skills/playbook/references/points.md#14-say-how-finished-it-should-be)** "Rough is fine", or "make visuals look better". | You |
| 15 | **[Follow up with specifics.](skills/playbook/references/points.md#15-follow-up-with-specifics)** Name what should change. "Improve it" says little. | You |

### While it works

| | | Who |
|---|---|---|
| 16 | **[Say the plan first.](skills/playbook/references/points.md#16-say-the-plan-first)** A sentence or two, then short updates. | Agent |
| 17 | **[Decide and carry on.](skills/playbook/references/points.md#17-decide-and-carry-on)** Ask only before something risky or hard to undo. | Agent |
| 18 | **[Do only what was asked.](skills/playbook/references/points.md#18-do-only-what-was-asked)** Other ideas go in a list at the end. | Agent |
| 19 | **[Test enough, then stop.](skills/playbook/references/points.md#19-test-enough-then-stop)** Affected tests once, the full suite once at the end, more when the risk is real. | Agent |
| 20 | **[Measure before making it faster.](skills/playbook/references/points.md#20-measure-before-making-it-faster)** Keep a change only if the numbers say so. | Agent |
| 21 | **[Run the real thing.](skills/playbook/references/points.md#21-run-the-real-thing)** Use it the way a person would. | Agent |
| 22 | **[Never bend the check.](skills/playbook/references/points.md#22-never-bend-the-check)** No weakened tests. After three failed rounds, a person steps in. | Agent |
| 23 | **[Keep slow commands short.](skills/playbook/references/points.md#23-keep-slow-commands-short)** Split long test runs and run the parts side by side. | Agent |
| 24 | **[Search just enough.](skills/playbook/references/points.md#24-search-just-enough)** A few narrow searches, then write. | Agent |
| 25 | **[Think for yourself.](skills/playbook/references/points.md#25-think-for-yourself)** Another agent's word is something to check, not an order. | Agent |
| 26 | **[Work out the numbers.](skills/playbook/references/points.md#26-work-out-the-numbers)** Calculate step by step before giving a figure. | Agent |
| 27 | **[Keep notes on long jobs.](skills/playbook/references/points.md#27-keep-notes-on-long-jobs)** So nothing is done twice after a break. | Agent |

### Finish

| | | Who |
|---|---|---|
| 28 | **[Get a fresh critic for work people will see.](skills/playbook/references/points.md#28-get-a-fresh-critic-for-work-people-will-see)** Two rounds at most. Here that's `/picky-review`. | Agent |
| 29 | **[Report all of it.](skills/playbook/references/points.md#29-report-all-of-it)** Changes, failures, assumptions and what wasn't tested. | Agent |
| 30 | **[Turn repeat mistakes into rules.](skills/playbook/references/points.md#30-turn-repeat-mistakes-into-rules)** A test, a lint rule or one line, and prune the old ones. | Both |

## Opus or Sonnet: what changes

| | Opus 5.6 | Sonnet 5.6 |
|---|---|---|
| **Give it** | Long coding jobs, drawings, 3D, animation, computer use, open problems with a score | Well-scoped fixes, data analysis, documents, content |
| **It tends to** | Check too much, read too many sources, stop when another agent objects | Ask too much, change more than you asked, search too long, leave things out of the report |
| **Points that matter most** | 10, 14, 19, 23, 24, 25 | 17, 18, 24, 27, 29 |
| **Price per million tokens, in / out** | $4 / $20 | $2 / $10 |

Haiku 5.5 suits sorting and extraction. Fable 5.2 suits leading many agents or days of unattended work. The [model guide](docs/models.md) has every task, its source, and where Anthropic's own pages disagree.

## Your roadmap

**First 5 minutes.** Send the first message above with a real job. In that job, say how you'll know it worked (6) and what must stay the same (7):

```text
Read https://github.com/0xdierich/opus-sonnet-playbook and work by it.
My job: converting long documents is slow. Find out why and fix the biggest
cause. Every test must still pass. Show me the time before and after.
```

**First week.** Install it. Do points 1 to 4 once. Run the same job on Sonnet 5.6 and Opus 5.6, and keep the cheaper one if you can't tell the results apart.

**Advanced.** Make the rules hold without you: deny rules, a `verify` skill that runs your app, checks in a Stop hook, CI on every pull request, and a `REVIEW.md` for the critic. The [field notes](docs/claude-code-practices.md) say what each one can and can't enforce. Building your own agent? Read the [Sonnet](skills/playbook/references/sonnet-5-6.md) and [API](skills/playbook/references/api-harness.md) notes.

## What's inside

| | |
|---|---|
| **`/playbook`** | The agent's points, plus the file for the model it's running on |
| **`/picky-review`** | Point 28: a new agent reviews finished work and backs each problem with proof |
| **[All 30 points](skills/playbook/references/points.md)** | What to do, why, which model, which source |
| **[Short rules](CLAUDE.snippet.md)** | For `CLAUDE.md`, if you don't want skills |
| **[Model guide](docs/models.md)** · **[Field notes](docs/claude-code-practices.md)** | For people who want the detail |
| **[Anthropic's own skills](docs/anthropic-skills.md)** | Which one to add for which job, from [anthropics/skills](https://github.com/anthropics/skills) |

## What we tested

We gave the repo and one line to fresh agents running Opus 5.6, with no other help. The first two read a local copy of the repo in place of the link.

| Message | What happened |
|---|---|
| "Read it and work by it", slow document converter | Read the rules and the Opus file, then took a baseline and fixed two causes. A document with 2,000 repeated headings went from 9.7 to 0.05 seconds. Tests unchanged and passing, and the same output on random input when we checked it ourselves |
| "Read it and work by it", a programme for a fair | Named all four places where the brief and the spreadsheet disagree (point 9), said which it followed, and asked about the two it couldn't settle |
| "Install it", from this GitHub link | Cloned the repo, copied the right files, showed the short rules and asked before touching `CLAUDE.md` |
| `/playbook`, add a `--limit` option | Handed the installed skill, it ran the tag filter before the limit, tested the edge cases, and listed two other bugs without touching them |

**That shows agents find the points and follow them. It doesn't show that results get better.** Nobody ran the same jobs without the playbook this time. In an earlier version we did, with 12 small runs, and saw no clear difference. The points may matter more on long, messy jobs. We haven't shown that.

**Not tested:** Sonnet 5.6, long jobs, 3D and animation, and a full `/playbook` or `/picky-review` run typed into a signed-in Claude Code. Both ways of installing work in Claude Code 2.1.355, which lists the two commands and the critic. [Everything we ran, with inputs](tests/).

## Good to know

**Install as a plugin instead.** Commands then start with `/opus-sonnet-playbook:`.

```text
/plugin install opus-sonnet-playbook --marketplace 0xdierich/opus-sonnet-playbook
```

**Cost.** About 310 tokens in every session, by Claude Code's estimate. A skill adds about 700 to 850 when it's used, plus the file for your model. The short rules in `CLAUDE.md` add a few hundred more to every session. Each critic round is a full extra agent run. Say "no review" to skip it.

**Nothing shows up?** Start a new session. Cloud sessions don't read `~/.claude`, so commit the files to your project's `.claude/` folder there.

**It asks, it doesn't enforce.** These are instructions. For rules that must hold, use deny rules, hooks and CI.

## Sources and thanks

Everything here restates these in new words. They're worth reading when you have the time.

- [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), Addy Osmani
- [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) and [Prompting Claude Sonnet 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6), Claude docs
- [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/), Lydia Hallie
- [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/), Addy Osmani
- [Which Claude model should you build with?](https://claude.dev/blog/which-claude-model-should-you-build-with/), Addy Osmani

**Similar projects:** Addy Osmani's [agent-skills](https://github.com/addyosmani/agent-skills) covers more engineering ground. [critique-loop](https://github.com/jarfa/critique-loop), [adversarial-review](https://github.com/ng/adversarial-review) and [metareview](https://github.com/dsifry/metareview) go deeper on review.

Made by [0xdierich](https://x.com/0xdierich). [MIT licence](LICENSE).
