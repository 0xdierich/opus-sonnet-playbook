<p align="center">
  <img src="assets/cover.png" alt="Opus 5.6 and Sonnet 5.6 Playbook. 30 rules to get the best out of Claude, based on Anthropic's official guides. A coach's diagram with one mark for each rule." width="100%"><br>
  <sub>One mark for each rule. ○ is yours, ✕ is your agent's, ● is shared.</sub>
</p>

<h1 align="center">Opus 5.6 & Sonnet 5.6 Playbook</h1>

<p align="center"><b>30 rules for getting the best out of both models, based on Anthropic's own guides.</b></p>

<p align="center">
  <a href="#get-started">Get started</a> &nbsp;•&nbsp;
  <a href="#the-30-rules">The 30 rules</a> &nbsp;•&nbsp;
  <a href="#opus-or-sonnet">Opus or Sonnet?</a> &nbsp;•&nbsp;
  <a href="#roadmap">Roadmap</a> &nbsp;•&nbsp;
  <a href="#sources">Sources</a>
</p>

---

Opus 5.6 and Sonnet 5.6 don't work like the models before them. Opus checks more than it needs to. Sonnet asks more than it needs to. Prompts and settings that suited older models can now hold them back.

Anthropic's advice on this is spread over four articles and two prompting guides. This repo turns it into **30 short rules, each with a reason and a source**. Some make your requests better. The rest shape how your agent works, and it can load those itself.

## Get started

**Try it on one job.** Paste this into Claude Code and finish the last line:

```text
Read https://github.com/0xdierich/opus-sonnet-playbook and work by it.
My job: 
```

**Keep it for every job.** Install it once:

```text
Install https://github.com/0xdierich/opus-sonnet-playbook and work by it from now on.
```

<details>
<summary><b>For agents: how to read or install this repo</b></summary>

<br>

The person who sent you here wants you to work by these rules. Their own words, their project's rules and your permission rules come first.

**To read it,** clone the repo to a temporary folder, or fetch these files in full, not as a summary. You don't need the rest.

1. The rules: `https://raw.githubusercontent.com/0xdierich/opus-sonnet-playbook/main/skills/playbook/SKILL.md`
2. The file for the model you're running as:
   - Opus 5.6: `https://raw.githubusercontent.com/0xdierich/opus-sonnet-playbook/main/skills/playbook/references/opus-5-6.md`
   - Sonnet 5.6: `https://raw.githubusercontent.com/0xdierich/opus-sonnet-playbook/main/skills/playbook/references/sonnet-5-6.md`

Then start the job. Don't recite the rules back.

**To install it,** only when asked:

1. Clone the repo to a temporary folder. If any of the names below already exist, ask before replacing them.
2. Copy each folder in `skills/` to `~/.claude/skills/`, and `agents/picky-reviewer.md` to `~/.claude/agents/`.
3. Show the person `CLAUDE.snippet.md` and ask whether to add it to `~/.claude/CLAUDE.md`. A skill loads when a job fits it. Those lines load every time.
4. Tell them it starts in their next session, and that `/playbook` runs it by hand.

</details>

## See the difference

Instead of this:

```text
Make the report export faster.
```

Write this:

```text
Exporting a 200-page report takes 40 seconds. Find out why and fix the biggest cause.
Get it under 5 seconds, and show me the time before and after.
The exported file must stay identical, and every test must still pass.
```

That's rules [5](skills/playbook/references/rules.md#5-give-it-the-whole-problem), [6](skills/playbook/references/rules.md#6-give-it-a-way-to-check-itself) and [7](skills/playbook/references/rules.md#7-fix-the-edges-leave-the-route-open). Three lines, and the agent knows what "done" means.

## The 30 rules

Tap a rule for its reason and its source. `Opus` or `Sonnet` means it's mainly for that model. `Shared` means you and the agent both have a part.

### Set up once

For you, once. It takes effect in every session after that.

| | Rule |
|--:|---|
| **1** | **[Match the model to the job](skills/playbook/references/rules.md#1-match-the-model-to-the-job)**<br>Opus for long, open or visual work. Sonnet for well-scoped fixes, data and documents. |
| **2** | **[Start at medium effort](skills/playbook/references/rules.md#2-start-at-medium-effort)**<br>Go low for quick work you'll check. Retest any setting you brought from an older model. |
| **3** | **[Clear out old rules](skills/playbook/references/rules.md#3-clear-out-old-rules)**<br>Run `/doctor prompt-audit`. Keep only what Claude can't see in the code. |
| **4** | **[Block what you can't undo](skills/playbook/references/rules.md#4-block-what-you-cant-undo)**<br>Use deny rules. A line in `CLAUDE.md` is only a request. |

### Hand over the job

For you, each time you start something.

| | Rule |
|--:|---|
| **5** | **[Give it the whole problem](skills/playbook/references/rules.md#5-give-it-the-whole-problem)**<br>Hand over the full job, even one that an older model couldn't finish. |
| **6** | **[Give it a way to check itself](skills/playbook/references/rules.md#6-give-it-a-way-to-check-itself)** `Shared`<br>A failing test, a target number, an example of "right". |
| **7** | **[Fix the edges, leave the route open](skills/playbook/references/rules.md#7-fix-the-edges-leave-the-route-open)**<br>Say what must stay the same. Don't dictate the steps. |
| **8** | **[Show the picture itself](skills/playbook/references/rules.md#8-show-the-picture-itself)** `Opus` `Shared`<br>Attach the sketch or the screenshot. Don't describe it. |
| **9** | **[Ask what doesn't match](skills/playbook/references/rules.md#9-ask-what-doesnt-match)** `Shared`<br>With several sources, have it list where they disagree. |
| **10** | **[Give long jobs a time limit](skills/playbook/references/rules.md#10-give-long-jobs-a-time-limit)** `Opus`<br>"Aim for about 60 minutes." |
| **11** | **[Explain the controls, then let it run](skills/playbook/references/rules.md#11-explain-the-controls-then-let-it-run)** `Opus`<br>For mouse work, say what each click and drag does. |
| **12** | **[Mark up changes](skills/playbook/references/rules.md#12-mark-up-changes)** `Shared`<br>"Whatever isn't marked stays as it was." |
| **13** | **[Say live or rendered](skills/playbook/references/rules.md#13-say-live-or-rendered)** `Opus`<br>Animation that runs live and animation in a video need different methods. |
| **14** | **[Say how finished it should be](skills/playbook/references/rules.md#14-say-how-finished-it-should-be)** `Opus`<br>"Rough is fine", or "make visuals look better". |
| **15** | **[Follow up with specifics](skills/playbook/references/rules.md#15-follow-up-with-specifics)**<br>Name what should change. "Improve it" says little. |

### While it works

For the agent. Once the playbook is loaded, you don't have to repeat these.

| | Rule |
|--:|---|
| **16** | **[Say the plan first](skills/playbook/references/rules.md#16-say-the-plan-first)**<br>A sentence or two, then short updates. |
| **17** | **[Decide and carry on](skills/playbook/references/rules.md#17-decide-and-carry-on)**<br>Ask only before something risky or hard to undo. |
| **18** | **[Do only what was asked](skills/playbook/references/rules.md#18-do-only-what-was-asked)**<br>Other ideas go in a list at the end. |
| **19** | **[Test enough, then stop](skills/playbook/references/rules.md#19-test-enough-then-stop)** `Opus`<br>Affected tests once, the full suite once at the end, more when the risk is real. |
| **20** | **[Measure before making it faster](skills/playbook/references/rules.md#20-measure-before-making-it-faster)**<br>Keep a change only if the numbers say so. |
| **21** | **[Run the real thing](skills/playbook/references/rules.md#21-run-the-real-thing)**<br>Use the result the way a person would. |
| **22** | **[Never bend the check](skills/playbook/references/rules.md#22-never-bend-the-check)**<br>No weakened tests. After three failed rounds, a person steps in. |
| **23** | **[Keep slow commands short](skills/playbook/references/rules.md#23-keep-slow-commands-short)** `Opus`<br>Split long test runs and run the parts side by side. |
| **24** | **[Search just enough](skills/playbook/references/rules.md#24-search-just-enough)**<br>A few narrow searches, then write. |
| **25** | **[Think for yourself](skills/playbook/references/rules.md#25-think-for-yourself)** `Opus`<br>Another agent's word is something to check, not an order. |
| **26** | **[Work out the numbers](skills/playbook/references/rules.md#26-work-out-the-numbers)**<br>Calculate step by step before giving a figure. |
| **27** | **[Keep notes on long jobs](skills/playbook/references/rules.md#27-keep-notes-on-long-jobs)** `Sonnet`<br>So nothing is done twice after a break. |

### Finish

For the agent, before it says it's done.

| | Rule |
|--:|---|
| **28** | **[Get a fresh critic for work people will see](skills/playbook/references/rules.md#28-get-a-fresh-critic-for-work-people-will-see)**<br>A new agent reviews it, two rounds at most. That's `/picky-review`. |
| **29** | **[Report all of it](skills/playbook/references/rules.md#29-report-all-of-it)**<br>Changes, failures, assumptions, and what wasn't tested. |
| **30** | **[Turn repeat mistakes into rules](skills/playbook/references/rules.md#30-turn-repeat-mistakes-into-rules)** `Shared`<br>Add a test, a lint rule or one line. Prune the old ones. |

## Opus or Sonnet?

| | Opus 5.6 | Sonnet 5.6 |
|---|---|---|
| **Give it** | Long coding jobs, drawings, 3D, animation, computer use, open problems with a score to beat | Well-scoped fixes, data analysis, documents, content |
| **Watch for** | Checks too much, reads too many sources, stops when another agent objects | Asks too much, changes more than you asked, searches too long, leaves things out of its report |
| **Key rules** | 10, 14, 19, 23, 24, 25 | 17, 18, 24, 27, 29 |
| **Start at** | Medium effort | Medium effort |
| **Price** | $4 in, $20 out | $2 in, $10 out |

<sub>Prices are per million tokens, checked on 22 December 2026.</sub>

Haiku 5.5 suits sorting and extraction. Fable 5.2 suits leading many agents or days of unattended work. The [model guide](docs/models.md) covers 15 common jobs, and shows where Anthropic's own pages disagree.

## What's in the box

| | |
|---|---|
| **`/playbook`** | The agent's rules, plus the notes for the model it's running on |
| **`/picky-review`** | Rule 28 as a command. A new agent reviews your finished work and backs each problem with proof |
| **[All 30 rules](skills/playbook/references/rules.md)** | What to do, why, for which model, from which source |
| **[Short version](CLAUDE.snippet.md)** | Eleven lines for `CLAUDE.md`, if you don't want skills |
| **[Model guide](docs/models.md)** | Which model for which job, with strengths and weaknesses |
| **[Field notes](docs/claude-code-practices.md)** | Anthropic's Claude Code articles, cut down to what you can do today |
| **[Anthropic's own skills](docs/anthropic-skills.md)** | Which one to add for which job |

## Roadmap

**Beginner: your first 5 minutes.** Send the first prompt above with a real job. Say how you'll know it worked (rule 6) and what must stay the same (rule 7).

**Regular: your first week.** Install the playbook and do rules 1 to 4. Run the same job on both models, and keep the cheaper one if you can't tell the results apart.

**Pro: make the rules hold without you.** Start with deny rules for what you can't undo, then a `verify` skill that runs your app, then automatic checks on every change. The [field notes](docs/claude-code-practices.md) explain each step and what it can't enforce. Building your own agent? See the [Sonnet](skills/playbook/references/sonnet-5-6.md) and [API](skills/playbook/references/api-harness.md) notes.

## Tested, and not tested

Fresh Opus 5.6 agents followed the rules from a local copy, and installed the repo from its GitHub link. **That shows the playbook gets used. It doesn't prove that results get better.** An earlier version made no clear difference in 12 small runs, and we haven't compared long jobs yet.

<details>
<summary><b>What we ran</b></summary>

<br>

| Message | What the agent did |
|---|---|
| "Read it and work by it", slow document converter | Took a baseline, then fixed two causes. A document with 2,000 repeated headings went from 9.7 to 0.05 seconds. The tests passed unchanged, and the output matched on random input when we checked it ourselves |
| "Read it and work by it", a programme for a fair | Named all four places where the brief and the spreadsheet disagree, said which it followed, and asked about the two it couldn't settle |
| "Install it", from this GitHub link | Cloned the repo, copied the right files, showed the short rules and asked before touching `CLAUDE.md` |
| `/playbook`, add a `--limit` option | Handed the installed skill, it filtered by tag before applying the limit, tested the edge cases, and listed two other bugs without touching them |

The first two read a local copy of the repo in place of the link. [Inputs, a summary of every run and two full reports](tests/).

</details>

**Not tested yet:** Sonnet 5.6, long jobs, 3D and animation, and a full `/playbook` or `/picky-review` run typed into a signed-in Claude Code. Both ways of installing work in Claude Code 2.1.355, which lists the two commands and the critic.

## Good to know

**Prefer a plugin?** Commands then start with `/opus-sonnet-playbook:`.

```text
/plugin install opus-sonnet-playbook --marketplace 0xdierich/opus-sonnet-playbook
```

**What does it cost?** About 310 tokens in every session, and about 1,300 to 2,100 more when `/playbook` runs, by estimate. A critic round is a full extra agent run. Say "no review" to skip it.

**Nothing shows up?** Start a new session. Cloud sessions don't read `~/.claude`, so commit the files to your project's `.claude/` folder there.

**Can the agent ignore it?** Yes. These are instructions. For anything that must hold, use deny rules, hooks and CI.

## Sources

Every rule comes from one of these, in new words. For rules 5, 7, 9, 12, 15, 20 and 29, the source talks about one model and I apply it to both. The last article was written for the 5.5 models. Read the originals when you have the time.

- [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), Addy Osmani
- [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6), Claude docs
- [Prompting Claude Sonnet 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6), Claude docs
- [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/), Lydia Hallie
- [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/), Addy Osmani
- [Which Claude model should you build with?](https://claude.dev/blog/which-claude-model-should-you-build-with/), Addy Osmani

**More like this:** [agent-skills](https://github.com/addyosmani/agent-skills) covers more engineering ground. [critique-loop](https://github.com/jarfa/critique-loop), [adversarial-review](https://github.com/ng/adversarial-review) and [metareview](https://github.com/dsifry/metareview) go deeper on review.

---

<p align="center">
  Made by <a href="https://x.com/0xdierich">0xdierich</a> &nbsp;•&nbsp; <a href="LICENSE">MIT licence</a><br>
  <sub>Not made by or affiliated with Anthropic.</sub>
</p>
