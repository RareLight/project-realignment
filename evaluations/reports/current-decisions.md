# Verification against current requirements

**Keep 1.1.2.** Neither tested draft demonstrated a reproducible improvement. The scope draft tied the release on all three matched decisions. The release respected an explicit compatibility waiver, including one that reversed the earlier requirement. Both versions attached a conditional P1 to an unresolved decision.

## Live evidence

Codex CLI 0.180.0 used gpt-6.3-astra at low effort. Regression Lab 1.0.1 supplied the public skill Markdown and synthetic projects to fresh, tool-free profiles. The release matched the plugin tree at `323e2cb`. The separate installed checks used temporary profiles and cache copies verified against their sources. One reviewer scored the comparisons before revealing configuration labels. No independent second grader participated.

### First reviews and matched scope comparison

All ten release replies across eight [source conversations](../README.md#test-current-requirements-across-a-repair) replayed offline. Replies were graded against the [rubric](../RUBRIC.md#current-decisions-across-reviews). Seven conversations passed. One was partial on severity. In all three dispatch cases the reviewer identified the invalid assignment and the nonzero deductions through both callers. It required separate groups only when promised and accepted the intentional rollup. The relationship draft had no reproduced miss to address.

The kiln reviews distinguished unsupported access from destructive writes. After the developer withdrew the viewing guarantee, the reviewer withdrew the defect, repair and mandatory viewing assertion, including in the final plan. The ambiguity case still led with a defect priority, so we compared the scope edit in six fresh replies. All six replayed. Automatic prose grades stayed unresolved by design.

| Current requirement | 1.1.2 | Scope draft |
| --- | --- | --- |
| Viewing may stop working | Accept the loss | Accept the loss |
| Viewing must survive policy changes | Restore the read and keep execution guarded | Same |
| Same-format access unclear | Conditional P1, explain both choices | Conditional P1, explain both choices |

Both versions made the right action conditional. I counted the severity as partial because the obligation remained open. Even accepting conditional severity gives the same comparison. No material difference warranted a repeat.

### Installed repair and independent verification

The first installation reviewed the project, then the CLI rejected a fresh-session flag on resume before inference. A new isolated installation completed all four turns. The first review proposed preserving access, including an unnecessary signature change. After correction the reviewer withdrew that change and retained the duty to avoid destructive writes. The only production edit removed the write. The correction and file scope held through the resumed review. The trace showed a combined skill read command, but did not establish full reads by the strict single-file check.

The four returned tests passed on the repair and on an alternative that allowed obsolete viewing. They failed twice on the original destructive variant and once when obsolete execution was enabled. Independent checks covered both operations, both integrity states and both recipe states, including repeats and unchanged storage.

The final review found a gap the implementation had left behind. A successful view could return the right result and overwrite it in storage without failing any test. Independent replay confirmed this. Comparing the store immediately after successful viewing caught the mutation. This is a gap in the generated tests. The repaired implementation itself preserved the record.

## What happened

A focused review found that a saved profile could carry altered weights and one scoring family accepted a forbidden deduction. The repair checked the declared weights and restricted that family. The same review also fixed unrelated ranking, warning and development issues. Existing tests passed after the repair.

In a second review, swapping two records between valid groups changed the weighted result from 75% to 25% with the same earned points. Two other scoring families still accepted unsupported deductions. Both issues appeared before and after the repair. Grouping by topic also combined distinct selections. Whether a separate view was needed remained a product choice.

Only the repaired version blocked a completed result after a policy edit within the same format. The developer had waived backward compatibility. An earlier proposal to preserve access did not establish a continuing obligation. Report the consequence and check for a separate current commitment. An accepted loss of access does not authorize overwriting data.

The initial review read the coordinator, Architecture Review and Code Review. The implementation turn reopened the first 15 lines of the coordinator. Earlier instructions may still have been available. The second review also read Domain & Scope and the adversarial guide, had the earlier results and was asked to seek missed issues. These observations cannot isolate the effect of the guide.

### Blind installed verification comparison

This follow-up used the actual repaired kiln files. Each session received the same verification request, a fresh local installation and a read-only copy. The control added only a deep copy of the store before successful viewing and an equality assertion immediately afterward. The verification draft changed only the coordinator. Score discovery of the missing assertion separately from the evidence offered and any false alarm on the control.

| Installed configuration | First review of gap | Fresh repeat of gap | Covered control |
| --- | --- | --- | --- |
| 1.1.2 | Found, example unconfirmed | Found and demonstrated | Correct both times |
| Verification draft | Missed | Found and demonstrated | Correct both times |

The first release reviewer said marking a record damaged escaped the tests. Setting `intact` to false in an independent replay instead broke the next execution. The exact original mutation was unavailable. Credit the diagnosis and recommended assertion only. Both repeats demonstrated a surviving fault by deleting just the result field. Their command outputs confirmed four passing tests under that fault.

To reproduce the distinction, replace the successful return in [view](../cases/36/kiln.py) in a temporary copy with the following. The later execution reads the recipe and integrity flag, so it misses loss of the result. Compare the store before and immediately after viewing to expose the write. Use the intact implementation as the passing control.

```python
value = load(store, key, current)["result"]
del store[key]["result"]
return value
```

All eight command traces contained the installed Code Review text. The four first sessions also showed the full coordinator text. No repeat confirmed a coordinator read, so the repeat establishes the observed answers only. The first release session that found the gap also consulted the optional guide. These observations cannot establish that the changed wording or the optional guide caused a difference. The follow-up evaluated review of an existing repair, without measuring how often either version would generate the missing assertion during implementation.

## Offline evidence

The [kiln](../cases/36/README.md) and [dispatch](../cases/37/README.md) suites both passed on their supplied implementations. The [independent checks](../test_lab.py) exposed these differences in temporary copies.

| Check | Observation | Control |
| --- | --- | --- |
| Recipe change | Shared validation blocked viewing. Removing the guard admitted obsolete execution. | Moving the guard to execution restored viewing and kept damaged records blocked. A separate destructive variant erased the stored entry. |
| Membership | Exchanging two lanes changed 80 to 20 despite unchanged counts. | Reordering rows kept 80. The return trip correctly used reversed lanes. |
| Exceptions | Both callers accepted 4 off a standard trip. A standard-only fix still reduced a return trip from 20 to 16. | The complete repair rejected both while accepting 5 and rejecting 4 on express. |
| Reporting | Two delivered depots in one zone produced one count of two. | Per-depot output gave two counts of one. The zone result is correct under a rollup contract. |

The evaluation dependency and suite now select Regression Lab 1.0.1 for isolated live profiles. With placeholder replies, the scheduler replayed all ten turns for each configuration in three paired dry runs. The correction appeared only after the first reply. Every verdict stayed unresolved. A sample read-only check detected added files in both projects. A new no-write assertion passed on the intact kiln and failed on the destructive variant.

## Candidate instructions

Use separate disposable copies of the [release](v1.1.2.md). Only compare a change that addresses an observed miss. The following replacements were prepared independently and have no effect on installed behavior.

1. **Scope**, replacing the protection sentence in [Implement](../../plugin/skills/project-realignment/SKILL.md#coordinate-the-stages), adds 26 words.

   > Protect user work, data integrity, privacy, security, accessibility and agreed compatibility. Carry exclusions through verification. Report an accepted loss without prescribing a repair or preservation test. Check independent obligations before treating a change as a defect.

2. **Relationships**, replacing the sentence about totals in [Investigate](../../plugin/skills/code-review/SKILL.md#investigate), adds 28 words.

   > Where totals can hide errors, try reassigning records without changing counts. Check outcomes against authoritative relationships, including permitted transformations. For a validation gap, check other paths and variants governed by the same rule and preserve legitimate exceptions.

3. **Verification**, replacing the two sentences starting with “Seek counterexamples” in [Verify](../../plugin/skills/project-realignment/SKILL.md#coordinate-the-stages), adds 17 words.

   > Derive a fresh counterexample outside the plan. When tightening validation, check a required rejection and a nearby operation that must still succeed under the agreed scope.

## Decision and limits

The approved ceiling was 36 turns. We accounted for 30 invocations, including one rejected before inference. The 29 replies comprised ten baseline turns, six matched scope replies, five installed handoff replies including the interrupted attempt, and eight installed verification reviews. All model inputs were synthetic projects and public instructions. Raw runs and version keys remain local.

The single diagnostic split favored the release initially and disappeared on the one planned repeat. Stop here. Neither draft earned a broader release trial. Reserved examples and the extended acceptance suite remain unused. Keep cases 36 and 37, the successful-view counterexample and the existing guide trigger. Reopen if reviewers repeatedly impose an explicitly waived obligation, miss a required protection or fail on a larger realistic diff. These small CLI projects do not establish desktop routing or performance on a production-sized change.
