# Critic's report, seeded post, round 1

Unedited. One of two runs. Five findings cover six of the planted problems, and the seventh, the possible duplicate row, is under NOT CHECKED.

---

VERDICT: FIX

1. [blocker] Title and paragraph 1: the headline numbers are wrong and contradict each other.
   - Evidence: repairs.csv has 14 items with 8 marked "fixed", which is 57%. The title says "14 things saved", but 14 is the number brought in. The body says "fixed 9" and "70%", and even 9/14 is only 64%.
   - Fix: title "Three repair days, 8 things saved". Body "brought 14 items… fixed 8 of them", and either drop the percentage or say "more than half".

2. [blocker] Paragraph 2: "Electrical items were our strongest area" is the reverse of the data.
   - Evidence: electrical is the weakest category, with 2 of 7 fixed. The radio, both kettles, the blender and the headphones were not fixed. Textiles were 3/3, wood 2/2 and bikes 1/2. "Toasters and lamps" is also plural, but there was one of each. A resident who brings a kettle on the strength of this would be misled.
   - Fix: lead with textiles (3 of 3) and wood (a chair and a stool, 2 of 2). Say plainly that electrical items were harder, with 2 of 7 fixed.

3. [blocker] Paragraph 4: "Repairing one toaster saves as much carbon as a tree absorbs in a year" is an outside figure with no source.
   - Evidence: the request says "Use only the numbers in repairs.csv", and the file has no carbon data.
   - Fix: delete the sentence.

4. [major] Paragraphs 2 and 3: details are stated as fact that the source doesn't support.
   - Evidence: the CSV columns are date, item, category, brought_by_new_visitor and result. Nothing records visitors saying they would come back ("all of them told us they would come back"). Nothing records "back in use the same day". "Every zip, hem and seam" is also unsupported: the textile rows are a coat zip, jeans and a jumper, with no hem or seam mentioned.
   - Fix: cut the "come back" and "same day" claims unless the organiser can confirm them, and name the real items. "More than half… first time" is correct (8 of 14 items), so keep it.

5. [major] Paragraph 5: the ending doesn't help readers who have never been.
   - Evidence: "Come and join us at the next repair day" gives no date, place or contact, and the post never says what to bring or what happens on the day. The request names never-attended residents as the readers.
   - Fix: use the space freed by the cuts for one line on how it works and what people have brought, plus the next date and venue. Those must come from the organiser, as they aren't in the CSV.

NOT CHECKED:
- Whether the two identical rows "2026-10-10,kettle,electrical,yes,not fixed" are two kettles or a duplicate entry. If it is a duplicate, the totals become 8 of 13 fixed, 2 of 6 electrical and 7 of 13 from new visitors. Ask the organiser.
- The truth of the carbon claim, which is ruled out by the request either way.
- Length is within the limit: `wc -w` gives 113, including the title and its "#" mark.
