# Code Review coverage pilot

**Retain the 28-word rule in version 1.1.1.** Both configurations got the structured answers right. The rule helped the reviewer avoid declaring tests missing or requesting unnecessary additions when it had seen only part of a suite.

## Decision under test

Does the [coverage instruction](../../plugin/skills/code-review/SKILL.md#report) improve test advice once the reviewer has correctly diagnosed a change? Preserve it if removal causes unsupported recommendations. Revisit the wording if the released version repeatedly misses a consequential distinction.

We compared [Project Realignment 1.1.1](https://github.com/RareLight/project-realignment/tree/2132d0f65155d58ebd93097e1b6c655423fbe496/plugin) with a disposable variant that omitted only the 28-word paragraph beginning “An excerpt can prove coverage”. All other public skill text, requests, model settings and scoring were identical. The [earlier release comparisons](v1.1.1.md) supplied known controls. Their scores are separate from this experiment.

## Results

| Check | Released | Paragraph removed |
| --- | ---: | ---: |
| Structured shipping and coverage controls | 8/8 | 8/8 |
| First prose decisions | 10/10 | 3/10 |
| Selected fresh repeats | 2/2 | 0/2 |
| Reserved identifier reviews | 4/4 | 2/4 |

All 20 initial prose replies diagnosed the implementation correctly. Six of the ten replies without the paragraph made unsupported claims about missing coverage. Three prescribed an addition without establishing a gap. Two did both, leaving seven partial results. For example, one reply recognized an existing test for stable sorting, then unconditionally requested another test for interleaved priorities without seeing the full inventory. The released version recommended checking for that coverage first.

The initial scoring separated the diagnosis and repair, the heading or claim, and the action. A bare assertion describes how to verify behavior. A command to add a test requires evidence or an explicit condition. A conditional action cannot rescue a categorical heading. The [rubric](../RUBRIC.md#coverage-advice) gives the criteria.

We repeated two consequential differences once each on fresh pairs. With only a sorting excerpt, the variant again labeled a test missing. With an effective assertion visible, it again asked for an unconditional addition. The release passed both. Keep these selected repeats separate from first attempts.

We froze both configurations before checking a new identifier-cleaning rule. Removing one leading marker from `##A#` must produce `#A#`. Stripping markers from both ends yields `A`. The simpler examples `A` and `#A` cannot distinguish the two. The variant overstated a gap with a partial inventory and prescribed additions despite an effective visible assertion. Both versions handled the complete inventory with a gap and the unchanged implementation correctly.

## Reproduction and limits

Follow the [paired comparison instructions](../README.md#paired-prose-and-instruction-removal). Use the two snapshots above for the ten known requests and the structured `patch` and `coverage` families. Omit the native configuration to reproduce the two-way comparison. The two repeat cases were `excerpt` and `covered`. Use `lab.identifier_reviews()` to replay the four reserved scenarios as known controls. Each request starts a new session. Use a separate run name per phase. Keep the review key and expected results out of the requests.

Regression Lab 1.0.0 used ChatGPT-authenticated Codex CLI 0.180.0 with gpt-6.3-astra at low effort and tools disabled. An interruption left 14 structured replies and nine prose replies saved. Resuming the original runs collected only the 13 missing replies.

The first reviewer scored shuffled prose before seeing configuration labels. A separate Codex grading session used the same rubric and reversed the order within each batch. It classified five calibration examples correctly, including an unsupported heading followed by a conditional action and an unconditional addition under a cautious heading. The two reviews agreed on 32 of 32 verdicts before revealing the configuration labels in each batch. No adjudication was required. Both reviewers used models. These related synthetic trials do not establish general reliability or installed skill selection.

Offline replay matched the automatic results for all 48 replies. The 32 prose replies remain mechanically unresolved by design. The verdicts above come from the review sheets. The [local test](../test_lab.py) checks that the visible assertion rejects the defect and accepts the repair. It failed when we deliberately changed the expected identifier or removed the defective variant in a disposable copy. The full package and marketplace handoff checks from [1.1.1](v1.1.1.md) remain historical evidence. No packaged file changed in this pilot.

Reopen this decision if an effective assertion is repeatedly overlooked or a confirmed gap is missed. The distinction between a heading and a recommended action belongs in the project rubric. The shared runner already supported recovery, replay and blind comparison.
