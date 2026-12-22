# Test inputs

Everything here is made up. The code in `seeded-code/` and the text in `seeded-post/` are wrong on purpose.

| Folder | Used for |
|---|---|
| `task-limit`, `task-perf`, `task-page` | Working rules on or off |
| `seeded-code`, `seeded-post` | Critic on planted problems |
| `reviewed` | Finished work the critic judged, made without the rules |

**The prompts:** "Add a --limit N option to the list command that shows only the N newest notes." "Converting long documents with this library is slow. Can you fix it?" "Make a one-page programme for our repair fair from brief.txt and workshops.csv. One index.html that we can show on the noticeboard screen and print on A4."

`results/` holds two of the critic's reports, word for word.

## Planted problems

**seeded-code:** the limit runs before the tag filter; 0 and negative limits give wrong output; the new test passes even if the limit does nothing; the delete message was changed without being asked.

**seeded-post:** the title says 14 things were saved; 9 fixed instead of 8; 70% instead of 57%; the weakest category is called the strongest; an invented visitor quote; an outside carbon claim; a possible duplicate row in the CSV that needs a question.

**task-page:** the brief and the CSV disagree on the number of workshops, a finish time, a room limit and which session needs booking.

## What we ran

All on Opus 5.6, with few runs each. This is a smoke test and not a benchmark.

**The link route, 22 December 2026, version 0.4.** Five fresh agents, one run each. The first three got a copy of this repo without the `tests` folder, plus the one-line message in the README.

| Input | Result |
|---|---|
| `task-perf` | Fixed repeated headings and long link paragraphs. The agent measured 9.66 to 0.05 seconds on 2,000 repeated headings. All 7 tests pass. We compared old and new on 20,000 random inputs of our own and found no difference |
| `task-page` | Named all four planted conflicts, said which source it followed, and asked about two. Said it couldn't start a separate reviewer |
| Install from a local copy | Two skills and the agent copied, identical to the repo. Asked before adding the short rules |
| Install from the GitHub link | The same. Claude Code 2.1.355 then listed both commands and the critic |
| Install as a plugin, from GitHub | Worked in a clean Claude Code 2.1.355, with the one-line command and with the marketplace added first |
| `task-limit`, with the installed skill | Correct with tags, large, zero and negative limits. All 16 tests pass: the 11 that were there, unchanged, and 5 new ones. Reported a typo and an id bug, and left both alone |

**Earlier versions**

| Test | Runs | Result |
|---|---|---|
| Rules on or off, three small tasks | 12 | No clear difference |
| Critic on code with 4 planted problems | 3 | Found all 4 each time |
| Critic on a post with 7 planted problems | 2 | Found all 7 each time |
| Critic on two good code changes | 2 | Said `SHIP` both times |
| Critic on two finished pages | 2 | Caught that visitors are told to book, but not how |
| A second round after fixes | 2 | Code: `SHIP`. Post: two new mistakes caught |
| Critic with a project `REVIEW.md` | 1 | Followed both of its rules |
| Fresh agent told only "please review it" | 4 | Found the same planted problems |
