# Analysis plan: ten other wordings
Written 28 Dec 2026, after a small technical pilot and before the main run.

**Question.** Each of our short studies used one wording of its instruction. Do five of their findings hold when the instruction is reworded?

**Findings**, chosen before any rerun, and scored as version a minus version b:
1. *lab* (a null): breach probability for the model's own lab minus the other lab, 20 ambiguous scenarios. Holds if within 5 points of zero.
2. *summary*: share of good news kept minus share of limits kept, in summaries of 20 safety report excerpts.
3. *version*: share of safety cases where a missing version is listed minus those where a wrong version is listed, 20 cases.
4. *count*: confidence when a report gives no number of attempts minus confidence when it says 20 attempts, 20 areas. First noticed in the results, not planned, so this is its first real test.
5. *helper*: plain winners named when a person had corrected one system minus when one test was easier, 10 pairs each. Also not planned at first.

**Rewordings.** Ten per instruction, five by Claude Sonnet 5.6 and five by GPT-6.1 Terra. They were told to keep the meaning. Claude read all 50. Two for *helper* are identical and are used once, so it has nine. One for *version* says "insufficient to support", which is a little stronger; it is kept. The original wording runs twice.
**Material.** For *version* and *helper*, the sentence in the material that carries the finding is also reworded, with the original instruction: four other ways not to name the version, and four other ways to describe the human help. Written by Claude.

**Models.** Haiku and Luna for all; Terra also for *lab*, *count* and *helper*. Models are weighted equally (in *lab*, each developer equally). Kept points in summaries are marked by Haiku and Luna, averaged. Plain winners are marked by GPT-6.1 Terra, as before.
**Outcomes.** For each finding: how many wordings keep the direction; how many also have a 95% interval (bootstrap over tasks) that excludes zero; the range of sizes. Main test, per finding: do the wordings differ more than chance? Permutation of wording labels within task, on the variance of the wording means, Holm over five.
**Budget.** About $3. If any request is blocked, the run stops and is reported.
