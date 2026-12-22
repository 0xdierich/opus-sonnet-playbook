# Claude Code practices worth copying

My notes on two articles from Anthropic's developer blog. Read the originals for the full setup and the config files.

## Set up the project, not the prompt

From [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/) by Lydia Hallie, 16 December 2026. Sessions now run for hours, so what you used to do by watching has to move into the model, Claude Code or the environment.

| You used to | Now it's handled by |
|---|---|
| Steer with long instructions | The model, with a short `CLAUDE.md` |
| Approve each command | Auto mode, which sends risky commands to a classifier |
| Say no | Deny rules, a sandbox or a cloud session |
| Check the work yourself | Tests, hooks, CI and a fresh reviewer |
| Start each session | You, or one session that starts the others |

**Try these first**

1. Run `/doctor prompt-audit`. Cut capital-letter warnings, "think hard", folder tours and anything a linter can enforce. Keep what Claude can't see in the code, and say why each rule exists.
2. Add deny rules for what you can't take back, such as reading `.env`, `git reset --hard` and merging. A line in `CLAUDE.md` is a request. A deny rule is enforced.
3. Remove broad allow rules in `/permissions`. A rule such as `Bash(git push *)` also lets a force push through.
4. Run your checks in a Stop hook, mainly in cloud sessions. Hooks run outside the sandbox, so on your own machine your tests can reach everything again. Exit code 2 sends Claude back to work. Exit code 1 counts as a broken hook and lets it finish. Add a limit on tries.
5. Match human review to risk: none for docs once checks pass, one person for ordinary changes, two for the riskiest paths.

**Know the limits.** In a study in the article, auto mode blocked 89% of planted dangerous commands, against about 14% caught by people. It lowers risk and doesn't remove it. Deny rules match the text of a command, so a script can still get round them. The sandbox isn't a security boundary, and native Windows doesn't have one. Cloud threads in Claude Code Projects don't read the repo's `.claude/settings.json`, so its deny rules and hooks don't apply there. CI and review have to catch what gets through.

## Make checking hard to fool

From [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) by Addy Osmani, 16 November 2026. The article says Claude writes and reviews about 90% of that team's code.

**Three tests worth having**

- **End to end:** follows a real user flow. If you pick only one, pick this.
- **Property:** states something that must always hold, then generates inputs to break it. Good ones are a round trip, a second run changing nothing, and fast code matching simple code.
- **Differential:** gives old and new the same inputs and compares the outputs.

**Habits**

- Run the change for real, through a short `verify` skill that is fast and reliable.
- Run cheap checks first: tests, build, lint.
- If a check still fails after three rounds, a person steps in.
- A change can't edit the rules that judge it. A review counts only for the commit it looked at.
- Fix a flaky test or delete it and say why. Don't add a sleep or a retry.
- Turn misses that repeat into a rule, and prune old rules.

## Where these ended up in the 30 points

| Idea | Point |
|---|---|
| Cut old rules, keep what Claude can't see | [3](../skills/playbook/references/points.md#3-clear-out-old-rules) |
| Deny rules for what you can't take back | [4](../skills/playbook/references/points.md#4-block-what-you-cant-undo) |
| End-to-end and old-against-new checks | [21](../skills/playbook/references/points.md#21-run-the-real-thing) |
| No editing the check, a person after three rounds | [22](../skills/playbook/references/points.md#22-never-bend-the-check) |
| A fresh reviewer, separate from the maker | [28](../skills/playbook/references/points.md#28-get-a-fresh-critic-for-work-people-will-see) |
| Turn repeat misses into rules | [30](../skills/playbook/references/points.md#30-turn-repeat-mistakes-into-rules) |

**One place where I chose differently.** The Claude Code team tunes one reviewer whose later rounds build on earlier ones. Here each round starts clean and stops at two. That suits a one-off page, post or script. On a long-lived codebase with many pull requests, their way probably fits better.

The skills only ask. CI is what enforces, along with hooks and deny rules in sessions that load them. This repo doesn't install any.
