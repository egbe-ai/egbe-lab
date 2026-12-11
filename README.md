# ![Egbe Lab — Studies and experiments](assets/readme/egbe-lab.svg)

[![Egbe.ai](assets/readme/company.svg)](https://egbe.ai/)
[![Egbe on LinkedIn](assets/readme/linkedin.svg)](https://www.linkedin.com/company/egbe-ai/)
[![Egbe on X](assets/readme/x.svg)](https://x.com/Egbe_ai)
[![Egbe Blog](assets/readme/blog.svg)](https://egbe.ai/blog/)
[![Read the article draft](assets/readme/article.svg)](studies/one-plan-100-codex-runs/article/README.md)
[![Browse all 101 plan snapshots](assets/readme/snapshots.svg)](studies/one-plan-100-codex-runs/data/planner-history/)

At Egbe, we build tools for people who run businesses with AI agents. Here we share studies from that work, with the prompts, revision histories, and measurements behind our findings.

## Studies

### One Plan, 100 Codex Runs

What happens when an agent gets one more chance to improve the same plan? We gave Codex a plan for a European Portuguese learning app. Each fresh session received the latest draft and the same request for one substantial improvement. Across 100 attempts, Codex made 98 edits. In 64 of them, a single improvement touched all five sections.

On run 57, Codex simplified a two-stage assessment into one conversation. It also wrote instructions for learners already halfway through the old assessment. That version had existed only in a draft. The instructions survived all the way to run 100. [Revision 57](studies/one-plan-100-codex-runs/data/planner-history/057.md) · [Final plan](studies/one-plan-100-codex-runs/data/planner-history/100.md)

[![64 of 98 edits touched all five sections. The median number of words per nonempty line rose from 27 to 127.](studies/one-plan-100-codex-runs/article/structure.png)](studies/one-plan-100-codex-runs/article/runs.tsv)

- **Read the study.** The article draft follows the decisions that persisted, changed, or resurfaced across revisions. [Article draft and figures](studies/one-plan-100-codex-runs/article/README.md)
- **Trace a revision.** Read the prompt and the one-line entry for each attempt, then open the corresponding plan. [Run log and prompt](studies/one-plan-100-codex-runs/data/RUNS.MD) · [All 101 snapshots, including the baseline](studies/one-plan-100-codex-runs/data/planner-history/)
- **Inspect the results.** The archive contains English translations. The per-run measurements use the original Russian plans. [Run-by-run measurements](studies/one-plan-100-codex-runs/article/runs.tsv) · [Analysis through run 100](studies/one-plan-100-codex-runs/data/ANALYSIS-100.MD)
