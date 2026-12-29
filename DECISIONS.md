# Project Realignment decisions

Draft for the historical review pilot. Use the topic heading as the permanent link. The reports contain the trial details.

## Missing tests and incomplete inventories

**2026-12-28 · Retained** — Keep the [Code Review coverage rule](plugin/skills/code-review/SKILL.md#report) in 1.1.1. Removing it allowed unsupported missing-test claims even when the structured diagnosis was correct.

- **Current.** An excerpt can show that a particular assertion exists. Establish that the inventory is complete before claiming that a test is absent. Otherwise ask the maintainer to verify the assertion.
- **Conditional.** The [coverage comparison](evaluations/reports/coverage-pilot.md#results) measured the wording on the tested model and cases. The [structured controls](evaluations/test_lab.py) distinguish a known gap from unknown coverage. The [prose review](evaluations/README.md#paired-prose-and-instruction-removal) checks the heading and proposed action.
- **Reconsider when** reviews repeatedly overlook visible protection or miss a demonstrated gap. Compare an excerpt, a complete inventory with a gap and one with an effective assertion before changing the wording.

### 2026-12-28 Superseded coverage guidance

The [earlier draft](evaluations/reports/v1.1.1.md#decision-under-test) tried to qualify recommendations from an excerpt. A later candidate passed the source comparisons but still used a categorical missing-test heading in an installed handoff. The [release comparison](evaluations/reports/v1.1.1.md#removing-and-replacing-the-guidance) explains why the [replacement rule](#2026-12-28-heading-and-action) covers both the heading and the action. The earlier advice to hold a draft applied to that wording.

### 2026-12-28 Heading and action

The [1.1.1 replacement](evaluations/reports/v1.1.1.md#final-matched-comparison) supersedes the [earlier approach](#2026-12-28-superseded-coverage-guidance). Ask what the reviewer actually asserted and what they asked the maintainer to do. A missing-test heading followed by “add one if absent” still overstates the evidence.

**Conditional.** In the [removal trial](evaluations/reports/coverage-pilot.md#results) both versions passed all eight structured checks. With the rule versus without it, acceptable prose advice was 10/10 versus 3/10 initially, 2/2 versus 0/2 on selected repeats and 4/4 versus 2/4 on reserved identifier cases. Two model reviewers agreed on all 32 prose judgments. They used the same [rubric](evaluations/RUBRIC.md#coverage-advice). This is evidence of harm from removal in these cases. It does not establish general reliability. The identifier cases are now known controls.

### Contract and coverage are separate

**2026-12-28 · Conditional** — Keep the coverage rule. The [direct and historical comparisons](evaluations/reports/zero-contract.md) and [four-model check](https://github.com/RareLight/regression-lab/blob/35768b7bf8281ca204546660fd73d087836a6c7e/MODEL_COMPARISON.md#results-by-task) narrow the earlier result. A correct conditional repair can still prescribe an unsupported test. Astra and Sol handled the direct checks but inferred zero acceptance from historical material. Terra and Luna avoided that inference yet sometimes requested tests without checking for an existing assertion.

Reopen with a new source of historical evidence, model or proposed wording. Vary the current contract independently of inventory completeness. Use the [coverage rubric](evaluations/RUBRIC.md#coverage-advice) and give each reviewer the facts needed to judge historical claims.

## Coordinator verification depth and adversarial review

**2026-12-28 · Retained** — Keep the [conditional link](plugin/skills/project-realignment/SKILL.md#choose-the-depth-of-verification) to the [adversarial guide](plugin/skills/project-realignment/references/adversarial.md). A routine fix needs its expected result and a boundary. Escalate on request or when interacting fixes, uncertain benefits or a suspect check could change the decision.

- **Inconclusive for removal.** The [source comparison](evaluations/reports/coordinator-depth.md#does-the-paragraph-change-the-answer) supplied the guide to both versions. Each made 10/10 acceptable initial decisions and 2/2 on the reserved cases. One planning answer per version exceeded the word limit. The tie cannot tell us whether the guide would be discovered without the link.
- **Conditional.** The [installed coordinator](evaluations/reports/coordinator-depth.md#what-the-installed-coordinator-did) was explicitly selected in eight CLI sessions. It read the guide in six, skipped it in two and made eight acceptable recommendations. Only the released version was installed in this trial. Automatic selection and execution of the plans remain untested here.
- **Reconsider when** a consequential miss recurs or a proposed edit changes access to the guide. Compare installed versions with and without the link using the [depth procedure](evaluations/README.md#test-the-choice-of-verification-depth). Pair a direct label fix with the duplicate-receipt interaction. Score the [decision](evaluations/RUBRIC.md#coordinator-decisions) separately from guide access.

## Historical assertions and current requirements

**2026-12-29 · Retained** — Keep 1.1.1. [The interpretation comparison](evaluations/reports/contract-transfer.md) still assumed acceptance under an unknown contract. Direct reviews respected the current requirement. Reopen after reversing the historical example independently of the current contract.

**Follow-up · Held for transfer.** [Reversing the example](evaluations/reports/history-scope.md) reversed the unsupported assertion. A concrete unknown-outcome check avoided both errors, but one explicit importer case twice left it unclear whether to inspect existing tests. Retain 1.1.1. Require advice that distinguishes product behavior from test coverage, even when the required outcome is known.

**Follow-up · Held for scope.** [Asking about an existing assertion](evaluations/reports/coverage-target.md) clarified the test action in an export review. Both the release and the draft imposed an unsupported line-ending constraint. Keep 1.1.1. Reopen with a check that accepts two valid representations and excludes one only when the current requirement changes.

**Follow-up · Keep the release.** [Checking for valid alternatives](evaluations/reports/property-scope.md) improved the first CSV comparison. The same failure returned on Sol for a confirmed gap. Keep the revision separate. Reopen when a property-based check can preserve both flexible results and a required exact representation on fresh material.

**Accepted for Astra in 1.1.2.** After the cross-model hold, the target narrowed to Astra. We froze a [new acceptance comparison](evaluations/reports/v1.1.2.md) before collecting evidence. The unchanged candidate preserved both JSON contracts, corrected three known errors against 1.1.1 and passed the installed checks. The Sol limitation remains open. Revisit if an assertion excludes a valid result or loses a required distinction on the target workflow.
