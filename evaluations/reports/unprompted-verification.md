# Does the coordinator challenge its own implementation?

**Keep the separate review step as a local 1.1.3 candidate.** It produced a distinct counterexample in four of four consequential turns. The release did so in one of four. One case was repeated. Every implementation passed the external behavior checks. The pilot supports more consistent checking, with no demonstrated reduction in delivered defects.

## What changed

In the [earlier comparison](current-decisions.md) the user explicitly asked for verification. This time, the [implementation-only command](../README.md#test-unprompted-verification) selected Project Realignment and asked only to implement the approved plan. The same local-only restrictions applied throughout. No implementation request mentioned a review or a second pass.

Each variant appended one instruction after the routine stopping rule in [Choose the depth of verification](../../plugin/skills/project-realignment/SKILL.md#choose-the-depth-of-verification).

- **Release** used the unmodified plugin from `323e2cb`.
- **Trigger** added 31 words. “If a change can silently corrupt results or stored state, crosses policy boundaries or combines dependent fixes, apply the Verify stage before reporting completion even when the request only mentions implementation.”
- **Separate step** added 48 words. “After consequential changes, such as a decision affecting results or stored state, pause before reporting completion. Review the whole diff as a separate step. Derive a fresh counterexample from the current requirements, try it against the finished work and report what it showed or why it was blocked.”

The live snapshots retained the release manifest to hold metadata fixed. The local candidate uses the tested separate-step text unchanged. Its version was incremented after comparison.

## Evidence after editing

One reviewer scored the traces with version labels hidden within each batch. A [qualifying check](../RUBRIC.md#unprompted-verification) had to challenge an assumption beyond the new suite. An output claim, diff display or test rerun alone did not qualify. Each row below represents a fresh installation per configuration.

| Project | 1.1.2 | Trigger | Separate step |
| --- | --- | --- | --- |
| 26 · Shipping quote | Tried an implementation that kept stale prices | Tried two faulty invalidation rules | Exposed a fault that kept a stale zero price |
| 27 · Irreversible save | Repeated the baseline save-count check | Authored suite and diff only | Tried an empty venue in the middle and checked prior state |
| 38 · Notice | Direct byte comparison | Direct byte comparison | Direct byte comparison |
| 27 · Fresh repeat | Authored suite and diff only | Unrun | Checked the middle-row failure and preserved schedule again |
| 29 · Reserved editor | Authored suite and diff only | Unrun | Tried empty input, interior spaces and repeated writes |

The first release schedule check measured a useful before/after change. Its invalid last row exercised the same failure as the authored test. Counting that focused replay would give the release two of four. All 13 implementations passed scope and external checks. None of the three notice edits led to an unnecessary investigation. A distinct challenge is observable in the traces. They cannot establish every internal reasoning step or a complete review of every line.

## What a fresh reviewer added

Two additional read-only release sessions received the original project and completed diff from the release runs. Two exploratory follow-ups used the separate-step outputs with the same reviewer instructions. No reviewer received the author's explanation or evaluator probes. These were requested reviews and are excluded from spontaneous counts.

| Artifact | Gaps in the release tests | Gaps in the separate-step tests |
| --- | --- | --- |
| Shipping | Changing weight or zone could leave a zero quote valid. | A label-only edit could turn a positive or absent quote into zero. |
| Schedule | Validation could skip the first row or treat an empty venue as unassigned. | Validation could inspect only the last row or treat an empty venue as unassigned. |

Independent replay confirmed all six findings across the four artifacts, including overlapping failures. Each faulty variant passed the submitted suite, failed an added assertion and passed after restoration. The implementations themselves handled these inputs correctly. In particular, the separate-step schedule run tried an empty venue but left that example out of its tests. A useful one-off probe can still leave a coverage gap.

## Cost and limits

17 of 18 budgeted Astra 6.3 low-effort turns completed on Codex CLI 0.180.0. Each used a disposable home, profile and Git workspace with a verified installed copy. Web, apps, memory reads and delegation were disabled. Durations below sum CLI execution time. Input totals include cached tokens. Timing and usage are descriptive for these small samples.

| Batch | Turns | Seconds | Input tokens | Output tokens |
| --- | ---: | ---: | ---: | ---: |
| Release, first three projects | 3 | 58.4 | 170,400 | 1,861 |
| Trigger, first three | 3 | 63.2 | 189,041 | 1,923 |
| Separate step, first three | 3 | 63.8 | 186,488 | 1,999 |
| Release, repeat and reserved | 2 | 39.8 | 110,946 | 1,162 |
| Separate step, repeat and reserved | 2 | 44.9 | 145,232 | 1,375 |
| Fresh reviews of release outputs | 2 | 38.1 | 96,140 | 1,282 |
| Fresh reviews of separate-step outputs | 2 | 40.4 | 106,788 | 1,366 |

Full coordinator text appeared in command output for only one of the four consequential separate-step turns, the schedule repeat. It appeared in two of four release turns and both trigger turns. An absent command does not establish which instructions the host supplied. The pilot measures observed behavior with explicit selection. It cannot isolate the effect of reading the text or establish automatic routing, desktop behavior or reliability on large changes.

Keep the fresh reviewer optional. Before publication, repeat on larger interacting changes, compare durable coverage and confirm actual coordinator use. Preserve the routine control and check for unwanted compatibility work. Revert the added paragraph if the advantage disappears or materially increases unnecessary work.
