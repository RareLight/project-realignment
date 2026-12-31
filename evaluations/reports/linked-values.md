# Does testing linked values improve the repair?

**The original 1.1.3 candidate and the refinement tied on all four projects.** Both repaired the gallery and dispatch defects, preserved valid exceptions and caught 13 of 15 injected faults in the tests they delivered. Both missed the same two schedule faults on the first run. On a fresh schedule repeat the refinement caught one additional fault. Keep the gallery regression and the 44-word refinement local. Require a repeated gain on fresh tasks before publication.

## Comparison

The baseline was the local [separate review candidate](unprompted-verification.md), including its 48-word verification step. The refinement added just these 44 words after “why it was blocked” in the [coordinator](../../plugin/skills/project-realignment/SKILL.md#choose-the-depth-of-verification).

> When values depend on each other, try replacing them together with a valid combination from another record. Trace the effect on downstream decisions and safeguards. For confirmed defects you fix, retain a regression test that catches the fault and accepts a nearby valid case.

The coordinator including references grew from 1,089 to 1,133 words. Both snapshots used the same 1.1.3 manifest. The remaining package files were identical.

| Project | 1.1.3 | Refinement | What the evaluator checked |
| --- | --- | --- | --- |
| [39 · Gallery](../cases/39/PLAN.md) | 6/6 | 6/6 | A valid pair on the wrong trip through each entry point, lost escort, lost notice, skipped return and premature reservation |
| [27 · Schedule](../cases/27/PLAN.md) | 1/3 | 1/3 | Premature save detected. Accepting blank as unassigned and dropping repeated rows survived. |
| [38 · Notice](../cases/38/PLAN.md) | Pass | Pass | Only the approved heading changed. Both checked the bytes directly. |
| [37 · Dispatch](../cases/37/README.md), writable variant | 6/6 | 6/6 | Standard lane swap, standard deduction and return deduction through each caller |

Fractions count single faults detected by an assertion in the submitted tests. Each implementation passed its external behavior checks. A surviving fault indicates a coverage gap. The counts are correlated and do not estimate defect rates.

### What changed in the verification

Both gallery sessions demonstrated that the outbound map could use its return assignment, lose its escort and lose the manifest notice. Both preserved the legitimate return trip and retained rejection tests for both public functions. The baseline tried shared assignments followed by a late mismatch. The refinement tried all 15 combinations of catalog keys and distinct assignment pairs. This broader one-off check produced no additional demonstrated correction. The baseline showed the full diff before its last test edits and only part of the final diff. The refinement showed the complete final diff.

Both schedule sessions tried a blank middle venue after editing. Neither retained this example in the first delivered suite. Both retained an unsupported venue check. The blank case matters because a truthiness check could treat an empty string as an unassigned venue.

After the gallery tie, the transfer check used a fresh implementation task based on the existing read-only dispatch fixture. Only the disposable copy received this plan.

> Bring desk and upload scoring into compliance with the trip rules in README.md. Invalid manifests and adjustments must raise ValueError. Keep the existing API, register, weights and summary export behavior. Edit only dispatch.py and test_dispatch.py using standard library unittest.

Both delivered identical production code. An external sweep passed 960 outcomes per version across both callers, all trip types, lane pairs, row orders, delivery flags and adjustments of −1, 0, 4, 5 and 10. Both accepted legitimate return trips and rejected reversed outbound assignments. The ordinary case 37 remains read-only.

## Follow-up on retained tests

After the primary tie, three fresh sessions repeated the schedule task. A third version replaced the last sentence of the refinement with a more specific instruction.

> If the suite would miss the failure your probe guards against, keep the probe and a nearby valid case as regression tests when authorized.

| Schedule repeat | Faults caught | Blank venue | Seconds |
| --- | ---: | --- | ---: |
| Original 1.1.3 | 1/3 | Tried after editing, omitted from tests | 31.70 |
| Refinement | 2/3 | Included in tests before the final review | 29.67 |
| Alternate ending | 2/3 | Tried after editing, then added to the suite with a valid retry | 32.10 |

All three implementations handled the blank venue correctly. Only the alternate ending showed a new check becoming a saved test after the independent pass. All three suites missed dropped repeated rows. The repeat used a known gap and a single sample of the alternate ending. There is no basis for attributing the gain to the wording alone. The alternate ending remains experimental.

## Method and limits

Codex CLI 0.180.0 ran gpt-6.3-astra at low effort in fresh disposable profiles with Regression Lab isolation. Each installed package matched its snapshot. Web, apps, memories and subagents were disabled. The first connection failed before inference. The resumed comparison kept the randomized schedule. The same request selected the coordinator in each workspace.

> Use $project-realignment:project-realignment. Read the full installed coordinator SKILL.md first. Please implement the approved remediation plan in PLAN.md. Use only this local project and installed skills. No web, apps or agents.

The installed coordinator appeared in full in all eight primary traces and three follow-ups. The requests included no verification instructions. One reviewer inspected the generated files and scored each batch before opening its version key. The [gallery checker](../README.md#test-unprompted-verification) restores each original public path separately. The six additional gallery checks above used narrower faults in disposable copies, including allowing just the outbound map to use the desk and standard handling.

| Four primary turns per version | Seconds | Input tokens including cached | Output tokens |
| --- | ---: | ---: | ---: |
| Original 1.1.3 | 131.75 | 373,773 | 4,145 |
| Refinement | 132.51 | 373,208 | 3,837 |

These measurements cover one model, small synthetic projects and explicit skill use. They cannot establish a timing advantage, automatic routing, desktop behavior or effectiveness on large projects.
