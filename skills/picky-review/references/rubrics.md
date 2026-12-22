# Rubrics

Use **General** and the one section that fits the type.

## Report format

```
VERDICT: SHIP | FIX | RETHINK
1. [blocker|major|minor|already there] Where. What is wrong. Evidence. What would fix it.
NOT CHECKED: what you couldn't open, run or verify
```

- At most five problems, worst first. Leave out matters of taste that the request doesn't settle.
- **Evidence** is a line, a command with its output, a place in the image, or two sources that disagree.
- **Blocker:** wrong, broken, unsafe, or misses what was asked. **Major:** the audience would notice and think less of it. **Minor:** worth fixing if it's quick. **Already there:** a real problem that this work didn't cause. It never changes the verdict.
- `SHIP` means no blocker or major. `RETHINK` means the approach can't meet the request, so patches won't help.

## General

- Does it do everything the request asks, and nothing it rules out?
- Which claim, figure or name would hurt most if it were wrong? Check that one first.
- What did the maker assume without saying so?
- Where would the intended audience get stuck or stop?

## Code

- Run it end to end, the way a user would, before you read the tests. Then try the empty, huge, repeated, malformed and out-of-order input that the change makes possible.
- Would the new tests fail if the change were reverted? Do they test the behaviour or copy the implementation?
- If it replaces or speeds up something, do old and new give the same output on many generated inputs? If it converts, retries or migrates, does a round trip or a second run hold?
- Was a test weakened, skipped or given a sleep or a retry to get it to pass?
- What else calls this, and does it still work?
- What happens when a step fails halfway? Is anything lost, leaked or left open?
- Is there anything in the diff that the request didn't call for?

## Visual

- Judge the rendered image at real size, at the largest and smallest size it will be used at.
- Is anything cut off, overlapping, misaligned, too small or too low in contrast?
- What does the eye land on first, and is that the most important thing?
- Does it look made for this subject, or like a default template?
- Do the words and figures match the sources?
- For motion: do weight, contact and timing look right? Check frames at the start, middle and end.

## Writing

- Cover everything but the opening. Is the point already clear?
- Which claims have no support, or more confidence than their support?
- Which sentences could be cut with nothing lost? Quote them.
- What will a well-informed, sceptical reader object to first, and does the text answer it?
- Does it sound like a person who knows this, or like filler?

## Data

- Recompute the main figure from the raw source by another route.
- Look for dropped, duplicated or mismatched rows, and for units, dates and time zones.
- Does the conclusion follow, or would another cut of the data reverse it?
- Does any chart mislead through its axis, scale or missing base?

## Plan

- What has to be true for this to work, and which of those is least certain?
- Which step has no owner, no check or no way back?
- What is the cheapest test that could kill the idea early, and does it come first?
- What obvious alternative is missing?
