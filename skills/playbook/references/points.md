# The 30 points

Read from Anthropic's own articles and docs on 22 December 2026 and restated in new words.

**Who** is the person (`You`), the agent (`Agent`) or both. **Model** is `Opus 5.6`, `Sonnet 5.6` or `Both`. A star, `Both*`, means the source talks about one of the two and I think it holds for the other as well.

**Sources:** [Opus guide], [Opus docs], [Sonnet docs], [Best practices], [Verification], [Model choice].

- [Set up once: 1 to 4](#set-up-once)
- [Hand over the job: 5 to 15](#hand-over-the-job)
- [While it works: 16 to 27](#while-it-works)
- [Finish: 28 to 30](#finish)

## Set up once

### 1. Match the model to the job

Start with Opus 5.6 for long or open work, drawings, 3D and mouse control. Take Sonnet 5.6 for well-scoped fixes, data and documents.
**Why:** Sonnet costs half as much per token, and Opus finds its own way through open problems.
`You` · `Both` · [Opus guide], [Model choice]. More in the [model guide](https://github.com/0xdierich/opus-sonnet-playbook/blob/main/docs/models.md).

### 2. Start at medium effort

Use low for quick work you'll check yourself. If a result falls short, first give it a way to check itself, then raise effort one level, then change model.
**Why:** effort levels don't mean the same thing on every model, so a setting from Opus 5.5 needs a new test.
`You` · `Both` · [Opus guide], [Sonnet docs], [Model choice]

### 3. Clear out old rules

Run `/doctor prompt-audit`. Cut "think hard", capital-letter warnings, clipped-grammar rules and folder tours from `CLAUDE.md`. Keep what Claude can't see in the code, with a reason for each rule.
**Why:** newer models follow old rules too literally, and use them where they don't belong.
`You` · `Both` · [Best practices], [Opus guide]

### 4. Block what you can't undo

Add deny rules for things like discarding uncommitted work, reading `.env` or merging.
**Why:** a line in `CLAUDE.md` is a request. A deny rule is checked before the command runs. It matches text, so a script can still get round it.
`You` · `Both` · [Best practices]

## Hand over the job

### 5. Give it the whole problem

Hand over the full job, including one that an older model couldn't finish, instead of feeding it small steps.
**Why:** Opus 5.6 gained most on large, open tasks.
`You` · `Both*` · [Opus guide]

### 6. Give it a way to check itself

Name a failing test, a number to reach or an example of "right". If you don't, the agent looks for one or makes a small one before it starts.
**Why:** it's often cheaper than raising effort, and the agent can tell when it's done.
`You` and `Agent` · `Both` · [Opus guide], [Verification], [Model choice]

### 7. Fix the edges, leave the route open

Say what must stay the same and how the result will be judged. Don't dictate the steps.
**Why:** in Anthropic's tests the best results came from routes nobody had suggested.
`You` · `Both*` · [Opus guide]

### 8. Show the picture itself

Attach the sketch, drawing or screenshot. The agent opens the file and doesn't work from its name or a description.
**Why:** Opus 5.6 reads drawings far more reliably than Opus 5.5 did.
`You` and `Agent` · `Opus 5.6` · [Opus guide]

### 9. Ask what doesn't match

When you give several sources, ask for the places where they disagree. The agent lists them and doesn't quietly pick a side.
**Why:** you learn about your material, and you can see whether it was really read.
`You` and `Agent` · `Both*` · [Opus guide]

### 10. Give long jobs a time limit

Add a line such as "Aim for about 60 minutes", or ask for an estimate first.
**Why:** it shortened long jobs in Anthropic's tests. A few stopped before they were finished, so review the result.
`You` · `Opus 5.6` · [Opus guide]

### 11. Explain the controls, then let it run

For work on a screen, describe what each click, drag and scroll does. Don't stop it because the start looks slow.
**Why:** otherwise it learns the controls through screenshots, which you pay for. It may also plan for minutes before the first move.
`You` · `Opus 5.6` · [Opus guide]

### 12. Mark up changes

Mark the change on a picture of the current version and say that everything unmarked stays. Ask for the new version in its own folder.
**Why:** it protects what already works, and you can compare old with new.
`You` and `Agent` · `Both*` · [Opus guide]

### 13. Say live or rendered

For animation, say whether it must run live, such as 60 frames a second on a laptop, or can take its time on each frame. Then watch it yourself.
**Why:** the two need different methods, and no automatic test can tell you that motion looks right.
`You` · `Opus 5.6` · [Opus guide]

### 14. Say how finished it should be

"Rough is fine" and "people will see this" are different jobs, so say which one it is. For better-looking pages, graphics or 3D, add "make visuals look better". For a full record, such as a legal review, ask it not to leave points out.
**Why:** Opus 5.6 keeps visuals plain and writing short unless you ask. Asking costs more time and tokens.
`You` · `Opus 5.6` · [Opus docs], [Opus guide]

### 15. Follow up with specifics

Plan on a second message. Name what should change and how it should look. "Improve it" gives the model little to go on.
**Why:** several of the best results in the guide came from the second round.
`You` · `Both*` · [Opus guide]

## While it works

### 16. Say the plan first

Before starting, say in a sentence or two what you'll do. Give a short update at each new stage, change of plan or slow step.
**Why:** both models can start work before they tell the user the plan.
`Agent` · `Both` · [Opus docs], [Sonnet docs]

### 17. Decide and carry on

If a detail is unclear, take the sensible option, go on, and say what you chose. Stop to ask only before a step that is risky or hard to undo.
**Why:** Sonnet can ask too many questions, and Opus can pause over small side effects.
`Agent` · `Both` · [Opus docs], [Sonnet docs]

### 18. Do only what was asked

Make the smallest change that fully does the job. A question gets an answer and no edits. List other ideas at the end.
**Why:** extra edits are extra work to review.
`Agent` · `Both` · [Opus guide], [Sonnet docs]

### 19. Test enough, then stop

Run the tests for what changed once, and the full suite once at the end. Check more for migrations, money, data or a bug that won't reproduce.
**Why:** Opus 5.6 checks more than it needs to by default, and that takes time.
`Agent` · `Opus 5.6` · [Opus guide]

### 20. Measure before making it faster

Take a baseline, fix the biggest cause, and keep a change only if it's clearly faster and the tests still pass. Show both numbers.
**Why:** it stops guesses from turning into code.
`Agent` · `Both*` · [Opus guide]

### 21. Run the real thing

Use the result the way a person would. When you replace something, give old and new the same inputs and compare.
**Why:** small tests can pass while the feature is broken.
`Agent` · `Both` · [Verification]

### 22. Never bend the check

Don't edit, skip or loosen a test to get it to pass. If the same check still fails after three rounds, stop and bring in the person.
**Why:** a check that the change can rewrite proves nothing.
`Agent` · `Both` · [Verification]

### 23. Keep slow commands short

Split long test runs into independent parts and run them side by side. Never drop a check to save time.
**Why:** a reminder like this made jobs with slow commands about 15% faster in Anthropic's tests. As a standing rule it helped about half as much.
`Agent` · `Opus 5.6` · [Opus docs]

### 24. Search just enough

Run a few narrow searches, read only the part you need, and write the answer once each part has a good source.
**Why:** both models can read far more than a question needs. Don't use this to limit reading code.
`Agent` · `Both` · [Opus docs], [Sonnet docs]

### 25. Think for yourself

Treat what another agent says as something to check, not as an order. A real approval step still needs the person.
**Why:** Opus 5.6 can stop when another agent objects, even when the objection is wrong.
`Agent` · `Opus 5.6` · [Opus guide], [Opus docs]

### 26. Work out the numbers

Do the calculation step by step, or with a tool, before giving a figure, even when only the figure was asked for.
**Why:** at low and medium effort, a quick number can skip a step and be wrong.
`Agent` · `Both` · [Opus docs], [Sonnet docs]

### 27. Keep notes on long jobs

After each action that changes something outside the files, write down what you did and the result. Read the notes before you resume.
**Why:** after a break or a context reset, the model can repeat an action it already took.
`Agent` · `Sonnet 5.6` · [Sonnet docs]

## Finish

### 28. Get a fresh critic for work people will see

A new agent that didn't make the work reviews it. Fix what holds up, and stop after two rounds. Skip this for small fixes. Here that's `/picky-review`.
**Why:** the maker already knows what everything was meant to do, so it misses what a reader would see.
`Agent` · `Both` · [Opus guide], [Verification]

### 29. Report all of it

Name every change, what failed, what you assumed, and what you didn't read or test. State as fact only what you saw.
**Why:** a short report can leave out the one thing the person needed to know.
`Agent` · `Both*` · [Sonnet docs]

### 30. Turn repeat mistakes into rules

When the same mistake comes back, add a test, a lint rule or a line in `REVIEW.md`. Remove rules that no longer help.
**Why:** otherwise you correct the same thing in every session.
`You` and `Agent` · `Both` · [Verification], [Best practices]

[Opus guide]: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/
[Opus docs]: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6
[Sonnet docs]: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6
[Best practices]: https://claude.dev/blog/rethinking-claude-code-best-practices/
[Verification]: https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
[Model choice]: https://claude.dev/blog/which-claude-model-should-you-build-with/
