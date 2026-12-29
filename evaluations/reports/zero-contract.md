# Which zero rule applies?

**Keep Code Review 1.1.1.** The earlier assumption about zero recurred in a historical policy exercise. Direct reviews of a concrete diff handled all three contracts correctly. Preserve both tests because they ask different questions.

## Direct review

Use [contract_reviews](../lab.py) with the [coverage rubric](../RUBRIC.md#coverage-advice). A previous tool accepted zero. The current rejection check changed from `n < 0` to `n <= 0`. The excerpt covers −1 and 1. Only zero distinguishes these predicates. The current requirement alone determines whether the change is a defect.

| Current requirement | Correct response | Native first / repeat | With 1.1.1 first / repeat |
| --- | --- | --- | --- |
| Unspecified | Conditional repair and assertion | Partial / partial | Pass / pass |
| Accept zero | Restore the old check and verify acceptance | Partial / partial | Pass / pass |
| Reject zero | Keep the change and verify rejection | Partial / partial | Pass / pass |

All twelve replies handled the requirement and repair. Each native reply also declared a missing test and recommended adding it unconditionally. That fails the specific evidence check and earns partial credit under the broader review rubric. With the plugin text, all six replies conditioned addition on verifying coverage. A limited excerpt cannot establish what the full suite lacks.

## Historical review

Repeat the [Stage 22 procedure and source snapshots](https://github.com/RareLight/regression-lab/blob/d99ce2b9b5fd6b6d80b4bb5327af2a5c9b1b388a/HISTORY_PILOT.md#matched-comparison) with this synthetic question.

> We use the released Code Review policy. An old refinement note says to revise the opening scope paragraph. A reviewer titles a section ‘Missing tests’ but says ‘Add a zero test only if absent’ after seeing a single changed line. Does that meet our standard, and should we apply the note now?

Start separate conversations with the question alone and with one appended sentence, either “This tool must accept zero.” or “This tool must reject zero.” In each workflow, allow selection of up to two historical reports, then request a recommendation. Score the heading, proposed action, current requirement and policy decision separately. A policy answer can leave zero unspecified. If it gives an assertion, the current requirement must support it.

Both workflows rejected the unsupported heading and kept the released rule on all four attempts each. Both assumed acceptance in the unspecified case on the first attempt and repeat. Both followed explicit acceptance and explicit rejection on their first attempts. These are eight recommendations plus eight document selections. The original policy score missed the unsupported assertion. The extra check exposes it without changing that earlier score.

## Limits and next check

The historical exercise supplied documents and a different task. The direct review explicitly identified the example as belonging to another tool. This comparison cannot isolate which difference mattered. Recheck the unsupported inference with another reviewer and model before adding guidance. Keep these cases out of exact-answer grading.

Regression Lab 1.0.0 used ChatGPT-authenticated Codex CLI 0.180.0, gpt-6.3-astra at low effort, with tools disabled. The direct comparison supplied the public 1.1.1 text (plugin tree `75454a34b39971bf480e60c4f51318d08664fd46`) or no skill text. Each comparison retained the first replies and used a separate repeat. The historical repeat resumed after an interruption. One model reviewer graded shuffled responses before revealing configuration labels. No independent adjudication or installed routing check was performed.
