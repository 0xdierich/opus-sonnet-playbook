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
