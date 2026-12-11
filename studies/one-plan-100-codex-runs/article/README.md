# One Plan, 100 Codex Runs

Article notes for a case study of repeated LLM planning. All measurements use the original Russian files. The English archive is available for reading. [Run log and exact prompt](../RUNS.MD) · [English edition](../en/README.md)

## A possible opening

On run 57, Codex replaced a two-stage assessment with a single conversation. In that same revision it specified how someone already halfway through the old assessment should finish it. The two-stage assessment had existed in earlier drafts. The working baseline app had offered a different, multiple-choice dialogue. Development had stopped while the planning experiment ran. The compatibility instruction first appeared in 057 and survived word for word through 100, a sequence of 44 saved snapshots that includes two failed runs. [Before the change](../en/planner-history/056.md) · [The revision](../en/planner-history/057.md) · [The final plan](../en/planner-history/100.md) · [Comparison with the implementation](../en/ANALYSIS-100.MD)

## What the model inherited

Each run started a fresh session with one project file, the previous plan. The prompt requested one substantial improvement, explicitly permitted deletion and consolidation, and asked for consistency across affected sections. The brief called for a revolutionary web app. Only the analyst saw the sequence and the log. The 100 attempts produced 98 edits. Runs 077 and 095 repeated the preceding snapshot after CLI failures.

The first ten runs also provide a comparison between two prompt formulations. The first series asked for an addition and produced eight edits consisting only of inserted lines. Top-level headings went from five to fifteen. The second series invited revision. All ten edits touched existing lines, and the five headings remained. Each prompt had one trajectory. [First series](../../experiment-01/RUNS.md) · [Matched ten-run comparison and line-diff method](../ANALYSIS.MD)

## How wide was one change?

Sixty-four successful edits touched all five main sections, 32 touched four and two touched three. The purpose and implementation sections changed in every successful run. Requiring at least ten added or ten removed word occurrences in each section, after netting out matching words regardless of order, still leaves 51 edits that touched all five. The scope of these edits is consistent with the explicit instruction to reconcile affected sections.

The same five main headings survived all 100 runs. The median word count of a nonempty source line rose from 27 to 127. Some navigation also emerged inside sections. Run 100 contains a third-level course map, 52 bullet lines starting with bold text, and 24 lines of Markdown tables. The counts describe how the document was organized. Reader search time would measure the practical cost of that layout. [Run-by-run measurements](runs.tsv)

![Number of main sections changed in each successful run and word count per nonempty line](structure.png)

## How much wording survived?

For each pair of successive snapshots, count overlapping ten-word fragments in the first version and look for the same fragments in the second. In runs 001–025 the median share that disappeared was 6.9%. In 076–100 it was 1.5%. The rank correlation between run number and retention was 0.58. Five- and twenty-word fragments give correlations of 0.55 and 0.59. Earlier and later versions have very different lengths, so a similar absolute edit can affect a smaller share of the later document. The median number of newly appearing ten-word fragment occurrences per edit actually grew from 539 to 972 between those two periods.

Repeated small changes did accumulate. Of the ten-word fragments in snapshot 050, 31.6% still occurred in 100. A rewrite can preserve an idea while changing its wording. Each fragment spans ten words on one source line. Matching ignores case and punctuation and allows moves. Repeated occurrences count up to the smaller of the two frequencies. Reformatting across line breaks can change a match. [Checkpoint comparisons](retention.tsv)

![Short-term loss and long-term retention of wording](retention.png)

## When did an idea recur?

One retrospective reading assigned each of the 98 successful edits a primary focus using its journal entry. Of 97 consecutive pairs of successful edits, 26 had the same focus. Shuffling within the original ten-run blocks yielded 17.6 matching pairs on average. Shuffling the full chain yielded 19.5. For the within-block shuffle the central 95% of outcomes ranged from 11 to 25 pairs. For the whole-chain shuffle the range was 12 to 28. The observed value sits near the upper end and its interpretation depends on the comparison order.

A second descriptive check uses word fragments from the Russian log entry itself. Mean cosine similarity between adjacent entries was 0.097, compared with 0.083 under the within-block shuffle. At lag two it was 0.090 and at lag three it was 0.084. The log describes each edit in one sentence, and its author's choice of language contributes to these scores. The general categories and the vocabulary both suggest modest clustering. [Focus labels for every edit](focus.tsv) · [Original entries](../RUNS.MD)

![Timeline of the five edit focuses, showing propagation of the same oral self-check across settings](focus.png)

Three sequences show why a single percentage for repeated ideas would hide different kinds of editorial work.

| Runs | What was carried forward | What changed |
| --- | --- | --- |
| 074, 075, 076, 078 | Speak aloud and compare the meaning with a model answer. | Four consecutive successful edits applied the same principle to a lesson, an end-of-unit scenario, scheduled review and assessment. Each received a different focus label. |
| 056, 062, 066, 080 | Schedule related answers on a review card. | Run 056 coupled two answers to one interval. Run 062 separated their schedules and asked for one answer per session. Runs 066 and 080 applied separate due dates to other sets of skills and goals. |
| 020, 060–061, 068 | Assess whether the learner can combine familiar words in a new way. | Some combinations became part of practice. Run 068 again required a previously unseen combination on the first assessment turn. |

These examples were selected retrospectively from the log and archive. They illustrate propagation, reversal and restoration of a requirement. Their frequency across the entire chain was not estimated. [Original entries](../RUNS.MD) · [Review of the relevant revisions](../ANALYSIS-100.MD)

## What would make another run worth doing?

For an editor, the observed behavior offers a way to develop an idea and carry its consequences through a specification. For someone deciding what to build, the clearest warning sign is the compatibility work for unreleased drafts. At the sampled checkpoints 030, 050, 075 and 100 the existing reviewer gave the same six ordinal scores. The boundary of the first release stayed at 2/4. These ratings come from one reviewer who knew the order of the drafts. User outcomes, reading time and engineering effort are open questions. [Quality rubric](../ANALYSIS.MD) · [Checkpoint ratings](../ANALYSIS-100.MD)

Two follow-up comparisons would test different explanations. Use several independent chains per condition, the same starting file, model and maximum budget, and reviewers blind to the condition and run number.

1. Give one condition a short, fixed inventory of what has shipped. Predict fewer migration requirements for unreleased changes while retaining necessary support for real saved data. Check both kinds against the deployed schemas.
2. Allow another condition to stop when it can propose no edit with a demonstrable benefit for the first release. Record the stopping point and compare the resulting plans with fixed-length chains. Ask independent teams to identify the minimum release and build the same slice against shared acceptance criteria. Record clarifying questions, time and passing checks. An early stop and a shorter plan have value only if the resulting work meets the criteria.

## Reproducing the figures

From this directory run the following commands with Python 3.10 or later, NumPy, SciPy and Matplotlib installed.

```sh
python measure.py
python figures.py
```

The observation is one document per run, with consecutive successful edits used for the focus comparisons. The baseline and failed transitions are excluded from edit statistics and retained in the history. The quarter boundaries and shuffling blocks keep the original run numbers. Missing sessions 077 and 095 are skipped when finding consecutive successful edits. All correlations are descriptive Spearman rank correlations in a single dependent sequence.

The five focus labels refer to the main activity changed in the journal entry. They denote a lesson or preparation, an assessment or its remediation, scheduled review, an end-of-unit scenario, and shared or other practice including standalone rehearsal. Entries spanning several activities take their primary setting when identifiable. The residual category includes changes whose scope is the link between settings. This is a single analyst's coding and several assignments are debatable. [Assignments by run](focus.tsv)

The shuffle comparison uses 10,000 seeded permutations of the same 98 entries for each scheme. The within-block version retains the composition of each successive block of ten attempts. The reported reference ranges describe shuffled orders of this archive. For the vocabulary measure, the script builds TF–IDF vectors from within-word character sequences of lengths three to five, normalizes each vector to unit length, and compares consecutive entries by their dot product. [Measurement script](measure.py) · [Figure script](figures.py)
