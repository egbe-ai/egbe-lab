# How iterations changed the quality of the Olá, Portugal! plan

Analysis of snapshots 000–030 of the second series and 000–010 of the first series · 10 December 2026 · Codex

## Conclusion

The plan revision deepened the learning mechanics. In the second series, lessons, cards, and dialogues were linked into a route where the learner masters a line, answers with a scaffold, uses it in conversation, and returns to it on schedule. The assessment came to distinguish understanding the question, choosing the relevant condition, and formulating an answer independently. The first series produced more separate ideas, including tasks on the appropriateness of forms of address and reading departure boards. [Final snapshot of series 1](../../experiment-01/planner-history/010.md) · [Snapshot 030 of series 2](planner-history/030.md)

The new prompt changed the nature of the edits, while growth continued. In the first series, **8 out of 10** edits were pure additions. In the second, **30 out of 30** affected existing text, and each step increased the length. By the tenth run, the second series plan was **28% longer** than the first series plan. By the thirtieth, it had grown from **4,036 to 69,892 characters**, a factor of **17.3**. The agent detailed the exercises, assessment rules, review, and state preservation within the same five sections. [Shared baseline plan](planner-history/000.md) · [First series log](../../experiment-01/RUNS.md) · [Second series log](RUNS.MD)

**Version 030 is suitable as a detailed specification for the learning cycle. A narrower scope of work is needed for the first release.** The plan already includes an end-to-end “At the Café” scenario. Mechanics for all six topics, three additional situations, optional voice recording, and transitions between versions are described alongside it. Some transitions concern intermediate experiment plans. The effect on learners remains a hypothesis, since the experiment measured changes to the document. [Implementation and checks in version 030](planner-history/030.md)

## Quality criteria

The assessment applies to the plan text. The scale is ordinal, from 0 to 4. **0** means the criterion is absent, **1** means there are isolated signs, **2** means it is partially covered, **3** means it is described consistently with a substantial gap, and **4** means the target in the table is met. One point reflects a transition between the described levels. This is a retrospective assessment by one author who knew the order of the snapshots. The profile shows criteria separately so a strong assessment does not hide an unclear first release scope.

| Criterion | What to look for | Target for 4 points |
| --- | --- | --- |
| Learning goal | Who is learning, what actions they are mastering, and whether the situations suit a Russian-speaking beginner in `pt-PT` | Observable everyday actions and modalities suited to A1 are specified for the main topics |
| Progression and feedback | How the learner moves from an example to independent action and what happens after an error | The lesson, dialogue, hints, and review form a route that can be continued after an error |
| Transfer and assessment | Whether the learner can complete a task when the voice, wording, or condition changes, and which assisted answers count | The check distinguishes independent performance from assistance and includes a combination not found in the ready-made examples |
| Coherence and readability | Whether a rule can be found in one place, and whether goals, route, points, cards, and saved state are consistent | The main rules are unambiguous and accessible without cross-referencing repeated passages |
| First release boundary | What ships first, what is deferred, and what is needed to move on to scaling | The minimum scenario, dependencies, out-of-scope work, and criterion for expansion are named |
| Feasibility and acceptance | What is reused from the application, what data and audio are needed, and how to check errors and recovery | There is a complete chain from the existing implementation through required data and dependencies to verifiable acceptance scenarios |

The CEFR scale was used to calibrate the goals. A1 assumes simple everyday tasks and, in conversation, allows for slow, clear speech, repetition, and assistance. This is a reference for content and difficulty; alignment of the whole course with A1 was not checked here. [Council of Europe — CEFR global scale](https://www.coe.int/en/web/common-european-framework-reference-languages/table-1-cefr-3.3-common-reference-levels-global-scale) · [CEFR descriptors for listening and interaction](https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors-search)

## How the quality profile changed

| Snapshot | Learning goal | Progression | Transfer and assessment | Coherence | First release | Implementation and acceptance | What determines the assessment |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [Shared 000](planner-history/000.md) | 2 | 2 | 1 | 3 | — | — | There are short lessons, cards, and dialogues with choices. This describes an existing application, so assessment of the first release and acceptance of new work do not apply. |
| [Series 1 · 010](../../experiment-01/planner-history/010.md) | 3 | 2 | 3 | 2 | 1 | 2 | There are independent answers and checks using new wording. The roles of several café modes overlap. Acceptance criteria are specified for individual features, while the overall scope of the release remains open. |
| [Series 2 · 005](planner-history/005.md) | 3 | 3 | 3 | 3 | 2 | 3 | A “two lessons → dialogue → review mistakes → retry” chain has appeared. Four combinations are already checked, but preparation for them within the lesson is still limited. |
| [Series 2 · 010](planner-history/010.md) | 3 | 3 | 3 | 3 | 2 | 3 | A mini-dialogue, a new voice, delayed review, and step-by-step review have been added. The first end-to-end topic has been identified, while the scope of the first release remains open. |
| [Series 2 · 015](planner-history/015.md) | 3 | 4 | 3 | 3 | 2 | 3 | Two wordings, a complete dialogue, oral rehearsal, and asking for a repeat teach the learner to sustain a conversation. The rehearsal can be skipped. |
| [Series 2 · 020](planner-history/020.md) | 3 | 4 | 4 | 2 | 2 | 3 | The opening turn checks a new combination of familiar words. The lesson, review, and memory use shared mechanics, but the rules are spread across several long paragraphs. |
| [Series 2 · 025](planner-history/025.md) | 3 | 4 | 4 | 2 | 2 | 3 | The lesson mini-dialogue prepares the learner for the full assessment, and one recording requires different answers in different situations. The check has become stronger and longer. |
| [Series 2 · 030](planner-history/030.md) | 3 | 4 | 4 | 2 | 2 | 3 | Transfer between topics and a progression from a Russian scaffold to audio have appeared. The document repeats rules and contains requirements for migrating intermediate versions and an assessment dependent on audio. |

By 020, the profile of the final version had already been reached on this scale. Edits 021–030 refine it within the same levels. For example, choosing a stall based on a message heard produces a more practical result, while repeating only the turns that did not pass saves the learner effort. The scale’s plateau keeps these changes visible in the description without artificially raising the assessment. [020](planner-history/020.md) · [021–030 in the log](RUNS.MD) · [030](planner-history/030.md)

## What successive edits accomplished

1. **001–010 · Formed a learning cycle.** In 001, the dialogue became the topic’s culmination. In 002, an error was linked to a card with independent input. In 003–005, the assessment came to depend on the question heard and its conditions, rather than a single successful version. In 006–010, intermediate practice, a new voice, and step-by-step review appeared. The benefit is that an error leads to a specific next step. The cost is additional branches for the assessment, cards, and attempt recovery. [001](planner-history/001.md) · [005](planner-history/005.md) · [010](planner-history/010.md)
2. **011–020 · Deepened existing actions.** In 014, rehearsal replaced passively revealing answers, and in 019, independent input took the place of choosing a translation. In 017, review begins after the lesson, so the learner benefits even if the assessment is postponed. In 020, the assessment first offered a combination of two familiar substitutions in the opening line. The changes affect the same learning sequence and require coordination between exercises, checks, and card schedules. [014](planner-history/014.md) · [017](planner-history/017.md) · [019](planner-history/019.md) · [020](planner-history/020.md)
3. **021–025 · Prepared for a stricter check, making it longer.** In 023, the listening task replaced guessing the answer from a hint with identifying the meaning of a line actually heard. In 024, the same recording requires two different answers, so memorizing a “recording → phrase” pair is insufficient. In 025, the mini-dialogue already includes a complete conversation opening. We pay for this precision with more actions: by 030, passing the topic’s assessment requires at least three confirmed conversation turns and four separate confirmations in the short check. Keeping the number of lesson exercises unchanged says nothing by itself about the time needed to complete them. [023](planner-history/023.md) · [024](planner-history/024.md) · [025](planner-history/025.md) · [030](planner-history/030.md)
4. **026–030 · Added transfer between topics and removed some unnecessary repetition.** In 026, an optional fair appeared. In 028, the learner extracts a new detail from the seller’s answer and chooses a stall; in 029, the same format was extended to three stops. The final choice requires listening, but remains a choice between two options. In 027, successful turns began to be retained when retaking the assessment, so targeted review partly offsets the cost of a stricter assessment. In 030, the scaffold is faded gradually during the lesson. [026](planner-history/026.md) · [027](planner-history/027.md) · [028](planner-history/028.md) · [029](planner-history/029.md) · [030](planner-history/030.md)

## Scale and nature of the changes

![Plan length by run. Both series start at 4.0 thousand characters; the first reaches 17.9 thousand in run 10, while the second reaches 22.9 thousand in run 10 and 69.9 thousand in run 30.](plan-growth.png)

| Interval | Characters at start → end | Growth | Edits involving line removal or replacement | Steps with reductions |
| --- | ---: | ---: | ---: | ---: |
| Series 1 · 000–010 | 4,036 → 17,892 | +13,856 | 2 / 10 | 0 / 10 |
| Series 2 · 000–010 | 4,036 → 22,945 | +18,909 | 10 / 10 | 0 / 10 |
| Series 2 · 010–020 | 22,945 → 46,238 | +23,293 | 10 / 10 | 0 / 10 |
| Series 2 · 020–030 | 46,238 → 69,892 | +23,654 | 10 / 10 | 0 / 10 |

Series 1 added ten second-level headings, one per run. Over 30 runs of series 2, only five such headings remained, as in the zero version. At the same time, the median length of a nonempty line grew from **196** to **695 characters**. The number of headings here hides the increased complexity: for example, the last line of the plan describes new states and several transitions during saved-state recovery at the same time. [First series snapshots](../../experiment-01/planner-history) · [Second series snapshots](planner-history) · [Final implementation](planner-history/030.md)

## Where the plan accumulated excess complexity

| Observation | What it changes in implementation |
| --- | --- |
| **The rule is written twice.** In 030, the description of scene selection, the second wording, shared components, and final comparison for the short check is repeated almost verbatim in lines 85–86. [030](planner-history/030.md) | One canonical description reduces the risk of inconsistency in the next edit. |
| **Drafts are treated as product versions.** In 030, the old fair without a stall identifier must be restored as a dialogue in the previous format. This corresponds to intermediate projects 026–027. In the inspected implementation 412d0a1, neither this fair nor its state exists. [026](planner-history/026.md) · [030, line 80](planner-history/030.md) · [Application code](../../ola-portugal-ptlearn/dist/app.js) | Migration should be tied to save schemas that were actually released. Compatibility with an unreleased draft adds a branch and tests without a clear user base. |
| **The first release boundary is open.** “At the Café” is named as the first end-to-end scenario, while three stops with final scenes and state recovery are also defined. The final scenes alone call for 12 recordings, 4 per stop. [030, lines 79 and 93](planner-history/030.md) | Reusing screens reduces code, but audio creation and checking, answers for different combinations, context preservation, and transition tests remain. |
| **The skill is measured narrowly.** The assessment checks typed text against predefined normalized variants. Voice recording is optional and intended for personal comparison. The main assessment depends on working audio, and checking the difficulty of natural pacing and two voices requires beginners. [030, lines 48–51 and 82–84](planner-history/030.md) · [CEFR, A1 descriptors](https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors-search) | The assessment indicator should be interpreted as audio comprehension and a written response in a prepared scenario. The set of acceptable variants should be checked with a native speaker `pt-PT`, and the audio playback and recovery after a failure should be tested on the target devices. |

## Practical conclusion

For the next iteration, I would choose **consolidating version 030 into a single release plan**, with an “At the Café” pilot and one required learning cycle. The main text only needs to define the goal, the learner’s path, the criteria for independent assessment, and the pilot’s boundaries. The table of transitions, hints, and saves can be moved to the acceptance criteria section, with one description per rule. Other stops, the microphone, and migrations should be justified by separate needs. The result of this revision should be checked against two conditions: the key cycle and edge-case scenarios are preserved, while the text volume and number of duplicate rules have decreased.

To check the **effect of planning mode**, compare several independent chains starting from the same snapshot, using the same model, budget, and number of runs. Give one group the current prompt, and the second group the same prompt with a requirement to explicitly shorten or simplify the section being updated while providing comparable benefit. Evaluate the versions blind using a rubric, and record volume, requirements that disappeared, and the increase in required states separately. An observed comparison of two chains is enough to draw conclusions about those chains themselves; repetitions are needed to assess consistency.

To check the **benefit to the learner**, compare the existing “At the Café” lesson with the new cycle in the pilot, using comparable lesson time. The primary outcome is completing a new everyday task from an unfamiliar recording, without a text hint, after a pause. The appropriateness of acceptable answers is evaluated against rules checked in advance. Record separately the completion rate, time, requests for help, and oral performance if it is part of the goal. These indicators will make it possible to distinguish gains from the course structure from a more demanding assessment within the app.

## Appendix · Effect of each run in the second series

The short descriptions are based on a comparison of adjacent snapshots and the log. Changes in length are measured in characters of the original Markdown.

| Run | Δ characters | Main effect on the plan |
| ---: | ---: | --- |
| 001 | +2,392 | A dialogue with independent input becomes part of completing the topic. |
| 002 | +1,636 | Error review returns the learner to difficult phrases before a new dialogue attempt. |
| 003 | +1,812 | A required key question is added; before the answer, it is available only through listening. |
| 004 | +1,240 | The same key question is checked under different conditions. |
| 005 | +1,869 | The assessment covers all four combinations; unchecked ones are moved to a short round. |
| 006 | +2,175 | A mini-dialogue replaces the written exercise at the end of the second lesson. |
| 007 | +2,419 | After assessment, key phrases move into spaced repetition. |
| 008 | +1,464 | Cross conditions check mastered phrases with a new combination of scene conditions. |
| 009 | +1,433 | A second speaker appears in the short round, and their recording is saved for review. |
| 010 | +2,469 | Review is divided into understanding the question, choosing the condition, and giving an independent answer. |
| 011 | +1,455 | Two natural phrasings of the question are learned and checked as one intention. |
| 012 | +2,246 | Cards cyclically change the phrasing or a secondary condition. |
| 013 | +2,248 | The full conversation moves from the main task to two follow-up questions. |
| 014 | +3,323 | The options are revealed after independent oral rehearsal. |
| 015 | +2,628 | The learner practices asking for a line to be repeated across different topics. |
| 016 | +3,586 | The opening line is transferred to a new conversational goal. |
| 017 | +2,024 | Spaced repetition of key answers begins after the lesson. |
| 018 | +1,380 | A step-by-step review replaces showing options in the mini-dialogue. |
| 019 | +3,002 | Formulating an answer independently replaces choosing a translation. |
| 020 | +1,401 | The first assessment turn requires a new combination of familiar elements. |
| 021 | +3,958 | The opening line enters review before the assessment. |
| 022 | +3,096 | A meaningful segment of the MP3 is reviewed before listening to the whole line again. |
| 023 | +2,112 | Checking the meaning of what was heard is separated from formulating the answer. |
| 024 | +1,611 | One recording under two conditions requires different answers, and the short check is expanded. |
| 025 | +2,869 | The mini-dialogue prepares the learner for the full conversation, including the first turn. |
| 026 | +3,168 | An optional market connects material from two topics. |
| 027 | +853 | When retaking the full conversation, only turns that did not pass are repeated. |
| 028 | +2,161 | At the market, the learner understands a new instruction by listening and chooses a stall. |
| 029 | +1,337 | The cross-topic dialogue format is extended to all three stops. |
| 030 | +2,489 | The lesson adds a transition from answering with Russian support to answering based on a question heard. |

## Sources and verification

- The unit of observation is an adjacent pair of snapshots from one series. The first series has 10 transitions; the second has 30. Both versions 000 are byte-for-byte identical. The first 10 transitions of each series were used for a direct comparison. The prompt wording was taken from the logs and corresponds to the respective series. In the first series’ log, the prompt for a future stage is recorded separately from the one actually used in runs 1–10. [First series](../../experiment-01/RUNS.md) · [Second series](RUNS.MD)
- Volume is the number of Unicode characters after decoding UTF-8, including formatting and line breaks. A pure insertion neither changes nor removes any existing line in a sequential line-by-line diff. Replacing a line counts as removing the old line and adding a new one. This indicator does not determine whether a feature was removed. The original implementation 412d0a1 was used to check the release boundaries. [Original snapshot](planner-history/000.md) · [Audio, exercises, and saving](../../ola-portugal-ptlearn/dist/app.js)
- The same starting point and model help compare these two cases. Each instruction has one trajectory, and edits within a chain depend on one another. The effect of the instruction cannot be separated from generation randomness, the influence of earlier edits, or differences in actual token costs. The snapshots show planning quality against expert criteria, volume, and the nature of the edits. There is no implementation of the new features or data on learner outcomes.

The numerical comparison can be reproduced from the project root using standard Python.

```python
from difflib import SequenceMatcher
from pathlib import Path

for folder in ("experiment-01", "experiment-02"):
    snapshots = sorted((Path(folder) / "planner-history").glob("*.md"))
    plans = [p.read_bytes().decode("utf-8") for p in snapshots]
    sizes = [len(text) for text in plans]
    inserts = []
    for before, after in zip(plans, plans[1:]):
        opcodes = SequenceMatcher(
            None, before.splitlines(), after.splitlines(), autojunk=False
        ).get_opcodes()
        inserts.append(all(tag in {"insert", "equal"} for tag, *_ in opcodes))
    print(folder, "sizes", sizes)
    print("first 10 pure inserts", sum(inserts[:10]))
    print("all pure inserts", sum(inserts))
    print("shrinking steps", sum(a > b for a, b in zip(sizes, sizes[1:])))
```
