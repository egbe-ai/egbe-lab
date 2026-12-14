# What changed in one plan over 100 runs?

The plan grew from 684 words to 51,012. The learner’s test went from seven required turns in draft 30 to three in draft 57. Yet the plan never specified everything the team would need to ship the first lesson. The prompt asked for one improvement to the learning experience on each pass. It gave the agent no stopping rule.

[How the café order changed](../README.md) · [Run log and prompt](../data/RUNS.MD) · [All drafts](../data/planner-history/)

## What the scores can tell us

![Word count for 101 snapshots and a matrix of six ordinal criteria for the ten reviewed drafts.](growth-and-ratings.png)

From draft 15 to 20, testing a skill in a new setting rose from 3 to 4, while coherence and readability fell from 3 to 2. A total would conceal that trade-off. In drafts 25, 30, 50, 75 and 100 the reviewer gave the same six ratings as in draft 20. Two criteria were already at the top of the scale. The reviewer was Codex and knew the order. The first release scored 2 out of 4 at all nine applicable checkpoints. The baseline described a working app, so the two criteria for new work were left blank.

[Scores](scores.tsv) · [Original review criteria](../data/ANALYSIS.MD) · [Later reviews](../data/ANALYSIS-100.MD)

## Where the extra detail went

![Implementation contributed 21,863 of the 42,315 additional words between drafts 20 and 100.](section-growth.png)

The Implementation section grew from 3,806 to 25,669 words. It alone ended up nearly three times the size of the **entire** plan at draft 20. This section mixes useful acceptance tests with instructions for older designs. Of the 68 final sentences labeled as referring to unreleased features, 65 were in Implementation.

Each section count excludes its heading. The title and five headings were unchanged, so the five differences add up to the net change. Word count cannot establish cost, reading time or engineering effort. [Per-draft counts](by-draft.tsv)

## Did earlier versions take up more of the plan?

![From draft 20 to 100, flagged sentences rose from 7 to 98. The highest share was 64 out of 1,388 in draft 61.](version-mentions.png)

| Draft | Search matches | Prose sentences | Share |
| ---: | ---: | ---: | ---: |
| 20 | 7 | 485 | 1.44% |
| 30 | 25 | 718 | 3.48% |
| 50 | 45 | 1,255 | 3.59% |
| 56 | 52 | 1,357 | 3.83% |
| 57 | 56 | 1,282 | 4.37% |
| 61 | 64 | 1,388 | 4.61% |
| 75 | 67 | 1,846 | 3.63% |
| 100 | 98 | 2,678 | 3.66% |

From draft 30 to 100 the number of matches almost quadrupled. Their share rose only 0.18 percentage points between those endpoints. The peak in between is visible when we divide by the number of prose sentences in the same draft.

The search covers wording such as “previous version,” “old save” and “migration.” The script splits prose at selected sentence boundaries, excludes headings and Markdown table rows, and counts a sentence once even if several terms match. The signature sentence about a started two-stage assessment falls outside the pattern. It was traced independently in all 44 snapshots from 57 through 100, including two unchanged copies.

One reader labeled all 98 matches in draft 100. Publication wording was aligned with the English edition and the labels were retained. The labels apply to these sentences only.

| Reading of the sentence | Count | Share of 98 | Implication for review |
| --- | ---: | ---: | --- |
| State from a draft-only feature | 68 | 69.4% | Request evidence that a shipped build could create this state. |
| Unclear | 24 | 24.5% | Ask the owner for a saved example or schema. |
| State in the existing app | 4 | 4.1% | Test that the update preserves real progress. |
| Unrelated use of the wording | 2 | 2.0% | Remove from the compatibility review. |

Several sentences can describe one requirement. A text match may miss a real rule or include an unrelated sentence. The counts cannot establish a number of development tickets, hours or affected users.

[Search results](version-rules.tsv) · [Labels, section, source line and full sentence](reviewed-matches.tsv) · [Search pattern](measure.py)

## What a shorter plan can hide

| Edit | Net words | Change in search matches | Change to the design |
| ---: | ---: | ---: | --- |
| 55 | −803 | −3 | Two final exercises became one. |
| 57 | −1,658 | +4 | Two assessment stages became one conversation. |
| 70 | −113 | +2 | A standalone pair of written answers was removed. |
| 90 | −5 | +2 | A final scenario gained alternative branches with separate schedules. |

Search matches increased in three of the four cuts. These are all the reductions by word count in this chain. Draft 90 gained five characters while losing five words. A word budget alone would miss the change in compatibility wording. [Run log](../data/RUNS.MD) · [Net changes](by-draft.tsv)

The largest cut also introduced a rule for a learner who had started an assessment that existed only in a draft. [Before](../data/planner-history/056.md) · [New rule](../data/planner-history/057.md?plain=1#L180) · [Same sentence in the final plan](../data/planner-history/100.md?plain=1#L301)

## How far a single edit reached

![64 edits touched all five sections. The median line grew from 33 to 164 words.](structure.png)

| Runs | Edits | All five sections | All five with a 10-word threshold | Median net words | Median loss of ten-word fragments | Median new fragments |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1–25 | 25 | 8 | 6 | +423 | 8.0% | 741 |
| 26–50 | 25 | 16 | 14 | +527 | 3.7% | 1,171 |
| 51–75 | 25 | 21 | 21 | +612 | 3.7% | 1,509 |
| 76–100 | 23 | 19 | 18 | +708 | 1.9% | 1,402 |

Of 98 edits, 64 changed five sections, 32 changed four and two changed three. Purpose and Implementation changed every time. For a stricter check, count occurrences of each word in the section before and after the edit. Cancel matching occurrences and require at least ten additions or at least ten deletions. Under this definition, 59 edits changed all five sections. The prompt explicitly asked for consistency across affected sections.

[Per-edit data](runs.tsv) · [Grouped results](periods.tsv). The last row of the download covers runs 21–100 separately and overlaps the four groups.

## How much wording carried over?

![A smaller fraction of ten-word fragments disappeared per edit later in the chain, while 27 percent of draft 50 fragments remained in draft 100.](retention.png)

Later edits added more new fragments while retaining more of the previous draft in percentage terms. A larger document can dilute the effect of a similar edit. The descriptive Spearman correlation between run number and retention was 0.57 for ten words, 0.56 for five and 0.59 for twenty. At the end, 11.7% of the ten-word fragments from draft 10 and 27.0% of those from draft 50 could still be found.

Each fragment is an overlapping sequence within one line. Matching ignores case, punctuation and position. Repeated matches are capped at the smaller frequency. Moving a line can preserve matches. Reflowing text can break them. A paraphrase may keep the underlying decision. [Checkpoint comparisons](retention.tsv)

## A topic label can miss a recurring idea

![Runs 74, 75, 76 and 78 applied spoken self-checks across four settings.](focus.png)

One retrospective coding of the journal assigned a primary focus to each edit. Of 97 consecutive pairs of successful edits, 26 had matching labels. In 10,000 seeded shuffles within ten-run blocks, the mean was 17.6 with a central 95% reference range of 11–25. Shuffling all edits gave 19.5 and 12–28. The comparison depends on the shuffle. A spoken self-check spread across four activities while the label changed each time. [Focus labels](focus.tsv) · [Journal](../data/RUNS.MD#L79)

## Reproduction

The data come from one dependent chain of [101 English snapshots](../data/planner-history/). Failed runs 77 and 95 repeat their predecessors. Both remain on timelines and are excluded from edit statistics. The baseline is included only as a starting observation. A word is a maximal run of word characters under Python’s Unicode regular expression after case folding. Counts include Markdown text. The English edition uses consistent wording for learner prompts. The word counts describe the archived text, not model usage.

With Python 3.10 or later, NumPy, SciPy and Matplotlib installed, run the following from the study root.

```sh
python3 article/measure.py
python3 article/results.py
python3 article/figures.py
python3 data/figures.py
```

[measure.py](measure.py) checks the labeled sentences against the snapshot, computes text statistics and runs the shuffle comparisons. [results.py](results.py) checks the recorded scores against both review reports, computes the section and period tables, locates each reviewed sentence, and draws the three main charts. [figures.py](figures.py) and [the historical chart script](../data/figures.py) draw the remaining figures. Ratings, topic assignments and sentence labels are existing judgments. New learner outcomes and implementation costs would require new observations.
