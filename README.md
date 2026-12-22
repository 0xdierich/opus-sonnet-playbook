<p align="center"><img src="assets/banner.png" alt="Your agent says it's done. Get a second opinion. A page of text with red corrections from a critic." width="100%"></p>

# Opus 5.6 & Sonnet 5.6 Playbook

**Anthropic's own advice for its two newest models, turned into skills your agent can use.** One of them gives your finished work to a critic who has never seen it.

`Unofficial` · `MIT` · For Claude Code. Not made by or affiliated with Anthropic.

## Start in one step

Paste this into Claude Code, or into a local session in the **Code** tab of the [Claude desktop app](https://code.claude.com/docs/en/desktop-quickstart):

```text
Read https://github.com/0xdierich/opus-sonnet-playbook
Tell me what it installs, then copy
- each folder in skills/ to ~/.claude/skills/
- agents/picky-reviewer.md to ~/.claude/agents/
```

Open a new session, then try it on something you've already finished:

```text
/picky-review my launch post in post.md, the numbers come from stats.csv
```

**Nothing to review yet?** Ask Claude to fetch the `tests/seeded-post` folder from this repo and run `/picky-review` on it. The post is wrong on purpose.

## What you get

| | What it does |
|---|---|
| **`/picky-review`** | A fresh agent, told nothing about how the work was made, finds up to five problems and backs each one with proof. Claude fixes what holds up. It stops after two rounds. |
| **`/playbook`** | Working rules for bigger jobs: agree on what "done" means, test in proportion to the risk, stay in scope. For work people will see, it also runs the critic. Say "no review" to skip that. |
| **[Model guide](docs/models.md)** | Which model for which job, with strengths, weaknesses and sources. |
| **[Field notes](docs/claude-code-practices.md)** | Anthropic's articles on Claude Code, cut down to what you can do today. |

## See it work

We planted mistakes in a newsletter post and gave the critic the data behind it.

> **The post:** "Electrical items were our strongest area."
>
> **The critic:** `blocker` "Electrical is the weakest category, with 2 of 7 fixed. [...] A resident who brings a kettle on the strength of this would be misled."

Claude fixed the post. Then a **second** critic, which knew nothing about the first, found two mistakes *that the fixes had introduced*: the post was now over its word limit, and it made a promise nobody had approved. Read both reports in full: [round 1](tests/results/post-round-1.md), [round 2](tests/results/post-round-2.md).

<sub>We started these rounds by hand, with the instructions and rubric in this repo. The installed command hasn't been tested from start to finish yet.</sub>

We ran two rounds on this repo too. They found ten problems, including a claim we hadn't tested and a cost we hadn't mentioned. All ten are fixed.

## Your roadmap

### First 5 minutes: get one honest review

1. Install with the prompt above.
2. Pick something finished: a page, a post, a script, a spreadsheet, a plan.
3. Run `/picky-review` with the file and, if you have one, the source it came from. Add `one round` to keep it cheap.

**You'll know it worked when** it shows proof for each problem, or tells you to ship.

### First week: change how you hand over work

1. Start one real job with `/playbook`. Say what's wrong, how to measure it and what must stay the same.
   ```text
   /playbook Converting long documents is slow. Find out why, fix the biggest cause, and keep every test passing.
   ```
2. Show, don't describe. Attach the sketch or screenshot itself.
3. Paste the [short rules](CLAUDE.snippet.md) into `CLAUDE.md`, a text file in your project's main folder that Claude reads at the start of each session. Then run `/doctor prompt-audit` to find old rules worth deleting.
4. Try the same job on Sonnet 5.6 and Opus 5.6. Keep the cheaper one if you can't tell the results apart.

**You'll know it worked when** you spend less time re-explaining and undoing.

### Advanced: make good work the default

For people who already use Claude Code on real projects.

1. Add a `REVIEW.md` to your project with what matters there. The critic puts it ahead of its own rubric.
2. Write a `verify` skill that runs your app the way a user would.
3. Turn mistakes that repeat into a test, a lint rule or a line in `REVIEW.md`.
4. Move the rules that must never break into deny rules, hooks and CI. [The field notes](docs/claude-code-practices.md) cover what each one can and can't enforce.
5. Building your own agent? Read the [Sonnet 5.6](skills/playbook/references/sonnet-5-6.md) and [API](skills/playbook/references/api-harness.md) references.

**You'll know it worked when** the same mistake doesn't reach you twice.

## Pick your model

| Job | Start with |
|---|---|
| Not sure, long coding jobs, drawings, 3D, computer use | **Opus 5.6** at `medium` |
| Well-scoped fixes, data analysis, content | **Sonnet 5.6** at `medium` |
| Fast back-and-forth where you read every reply | **Sonnet 5.6** or **Opus 5.6** at `low` |
| Sorting, routing, extraction | **Haiku 5.5** |
| Leading many agents, or days of unattended work | **Fable 5.2** |

| | Strong at | Watch for |
|---|---|---|
| **Opus 5.6** | Images and drawings, 3D and animation in code, open problems with a score to beat | Checks more than you need, reads too many sources, may start before it tells you the plan |
| **Sonnet 5.6** | Half the price per token, faster, careful with documents | Too many questions, edits you didn't ask for, long web searches, thin final reports |

Anthropic's sources disagree on who should do everyday bug fixes, and some advice is only confirmed for the 5.5 models. [The full guide](docs/models.md) marks both.

## Add Anthropic's own skills

[anthropics/skills](https://github.com/anthropics/skills) goes well with this.

| You're making | Add |
|---|---|
| A page or app | `frontend-design`, and `webapp-testing` to check it in a browser |
| Your own skill | `skill-creator` |
| An MCP server | `mcp-builder` |
| Word, PowerPoint, Excel or PDF files | `docx`, `pptx`, `xlsx`, `pdf` |

[All of them, by job](docs/anthropic-skills.md).

## Does it really help?

Here's everything we ran, including what made no difference. These are small, made-up tasks with few runs, all on Opus 5.6. It's a smoke test and not a benchmark. [Inputs and answer key](tests/).

| Test | Runs | Result |
|---|---|---|
| Critic on code with 4 planted problems | 3 | Found all 4 each time |
| Critic on a post with 7 planted problems | 2 | Found all 7 each time, grouped into five findings and one question |
| Critic on two good code changes | 2 | Said `SHIP` both times |
| Critic on two finished pages | 2 | Caught that visitors are told to book, but not how |
| A second round after fixes | 2 | Code: `SHIP`. Post: two new mistakes caught |
| Critic with a project `REVIEW.md` | 1 | Followed both of its rules |
| Fresh agent told only "please review it" | 4 | **Found the same planted problems** |
| `/playbook` rules on or off, three small tasks | 12 | **No clear difference** |

**So why use it?** The rubric didn't find more than a plain "review it" from a fresh agent. What you get is that review already set up: proof for each problem, a limit of five, a clear verdict and a place to stop. The playbook rules may matter more on long jobs. We haven't shown that.

**Not tested:** Sonnet 5.6, long jobs, 3D and animation, whether a fresh critic beats asking the same agent to check itself, and `/picky-review` or `/playbook` run as installed commands, by either install route. We started every run above by hand with the same instructions.

## Good to know

**Cost.** About 290 tokens in every session, by Claude Code's estimate. A skill adds about 700 to 1,000 when it's used, plus its reference file. Each review round is a full extra agent run, so skip it for throwaway work. Claude can also start either skill by itself when a task fits. Say "no review" if you don't want one.

**Install as a plugin instead** (Claude Code v2.1.275 or later). Commands then start with `/opus-sonnet-playbook:`.

```text
/plugin install opus-sonnet-playbook --marketplace 0xdierich/opus-sonnet-playbook
```

**Nothing shows up?** Start a new session. Cloud sessions don't read `~/.claude`, so commit the files to your project's `.claude/` folder there.

**It asks, it doesn't enforce.** Skills are instructions. For rules that must hold, use CI, hooks and deny rules.

## Sources and thanks

Everything here restates these in new words. Read the originals, they're good.

- [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), Addy Osmani
- [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/), Lydia Hallie
- [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/), Addy Osmani
- [Which Claude model should you build with?](https://claude.dev/blog/which-claude-model-should-you-build-with/), Addy Osmani
- [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) and [Prompting Claude Sonnet 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6), Claude docs

**Similar projects:** [critique-loop](https://github.com/jarfa/critique-loop), [adversarial-review](https://github.com/ng/adversarial-review) and [metareview](https://github.com/dsifry/metareview) go deeper on code and process. Addy Osmani's [agent-skills](https://github.com/addyosmani/agent-skills) has a doubt-driven development skill.

Made by [0xdierich](https://x.com/0xdierich). [MIT licence](LICENSE).
