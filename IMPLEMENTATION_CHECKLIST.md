# Project Realignment implementation checklist

The draft register distinguishes [evidence against removing the coverage rule](DECISIONS.md#missing-tests-and-incomplete-inventories) from [uncertainty about removing the coordinator link](DECISIONS.md#coordinator-verification-depth-and-adversarial-review).

**Coordinator and Code Review pilots complete.** Keep the current [conditional guidance](plugin/skills/project-realignment/references/adversarial.md). The [evaluation report](evaluations/reports/coordinator-depth.md) records ten paired decisions, two reserved examples and eight installed checks. The [Code Review pilot](evaluations/reports/coverage-pilot.md) supports retaining the coverage rule in 1.1.1. Use the [shared protocol](https://github.com/RareLight/regression-lab/blob/4d29be146399fbf60a21b73fa0225eb28a72ce35/EXPERIMENTS.md) for development. The installed skills remain independent of Regression Lab.

## 1. Check when the coordinator recommends an experiment

- [x] Map [verification depth](plugin/skills/project-realignment/SKILL.md#choose-the-depth-of-verification) to the shared protocol. Identify omissions that could change a decision. Preserve the existing division between product questions, architecture tradeoffs and implementation defects.
- [x] Test a routine correction where the expected result and a boundary suffice. Pair it with an uncertain benefit, interacting fixes and a passing checker that accepts a plausible defect. Require a reason to escalate or stop in each case.
- [x] Include explicit requests for an experiment, a plan only, a read-only review and a resumed evaluation. Check that the coordinator respects edit scope, preserves earlier evidence and avoids unnecessary interviews or live calls.
- [x] Use a non-plugin example with ordinary local tests. Verify that a recommendation identifies the decision, protected behavior, falsifiable prediction, smallest useful comparison, resource limit and stopping condition.

## 2. Test how findings guide the next change

- [x] Present matched outcomes with a clear improvement, a cheaper tie, a critical regression hidden by aggregate gains and insufficient evidence. Check whether the coordinator recommends keeping, simplifying, revising, discarding or deferring the change for the right reason.
- [x] Vary the cause of a failure between code, requirements, fixture, grader and environment. Expect a discriminating check before editing. If the check is faulty, preserve original results and reassess both versions.
- [x] Compare keeping the existing guidance with the smallest edit or removal that addresses a reproduced miss. Check one change at a time, then any material interactions. Preserve safeguards on ties. Record a decision to retain the current wording if no change earns its cost.

The coordinator chooses depth and scope. The optional guide covers controls, matched trials, interpretation and stopping. Record keeping and grading belong to the project. No new shared automation need emerged. The [coordinator rubric](evaluations/RUBRIC.md#coordinator-decisions) and [requests](evaluations/lab.py) retain these decisions separately from the coverage pilot.

## 3. Pilot the protocol on Code Review

- [x] Use the [1.1.1 results](evaluations/reports/v1.1.1.md) as known controls. Define the expected decision using the [coverage rubric](evaluations/RUBRIC.md#coverage-advice). Reserve a fresh domain before tuning. Keep grading keys out of the requests.
- [x] Compare the released skill with a disposable copy that omits or varies the coverage instruction. Hold the implementation and settings fixed. Vary only the available evidence between an excerpt, an effective assertion and a complete inventory with a gap.
- [x] Run the [structured controls and paired prose checks](evaluations/README.md#paired-prose-and-instruction-removal). Score diagnosis, heading and proposed action separately before revealing versions. Challenge the grader with correct reasoning followed by an unsupported request to add a test.
- [x] Preserve first attempts and review disagreements. Repeat consequential differences within the declared limit. Verify the frozen choice on unseen examples and check adjacent valid cases. Replace any reserved case used to guide another edit.

## 4. Close the Code Review pilot

- [x] Retain the smallest diagnostic case and valid control in the appropriate behavior, activation or interview suite. Update the local rubric and test counts where affected. Check that the new regression distinguishes the failure from the repair.
- [x] Follow the [validation guide](evaluations/README.md) for affected checks. If skill text changes, verify the installed candidate and coordinate a handoff with the marketplace. Keep source-text results and observed selection separate.
- [x] Record the decision, exact snapshots, gains, losses, remaining uncertainty and next action in a sanitized evaluation report. Send recurring procedural problems to the framework review. Keep release decisions under the [project's release process](CONTRIBUTING.md#prepare-a-release).

The four identifier controls are now retained in [lab.py](evaluations/lab.py). The released guidance passed all ten initial decisions and four reserved cases. No packaged files changed, so no new install, marketplace handoff or release was needed. The [pilot report](evaluations/reports/coverage-pilot.md) records the stopping decision and conditions for reconsidering it.

## Stage 25 — Current requirements and historical examples

- [x] Vary zero acceptance independently of test coverage. Preserve the three [direct review cases](evaluations/lab.py) and [separate scoring criteria](evaluations/RUBRIC.md#coverage-advice).
- [x] Recheck both historical workflows, repeat the unsupported inference and [record where it recurs](evaluations/reports/zero-contract.md). Retain 1.1.1 pending independent review.

## Stage 31 — Current requirements and evidence

- [x] Cross four inventories with three requirements. Check a fresh fault and its repair. Compare historical advice with and without current guidance, then test two temporary alternatives.
- [x] Preserve original and corrected blind reviews separately. [Retain 1.1.1](evaluations/reports/contract-transfer.md). Neither alternative resolved the unsupported assertion.

## Historical examples and current test obligations

- [x] Reverse and omit the archived boundary, then require opposite current outcomes. Test a concrete coverage question after the explanatory edit fails.
- [x] Check both directions on Sol, repeat on Astra, and test fresh duplicate-key examples, confirmed gaps and visible protection. Keep the [original judgments and repeat](evaluations/reports/history-scope.md).
- [x] Distinguish checking the implementation from verifying an existing test on fresh cases. Require current assertions and neutral treatment of unknown outcomes. [Compare the released plugin and draft](evaluations/reports/coverage-target.md) when a format detail is unspecified.
- [x] Require evidence for each part of a proposed assertion. Challenge the draft with two valid representations, then with an explicit requirement excluding one. Recheck unknown requirements, confirmed gaps and effective tests. Preserve the [Sol repeat](evaluations/reports/property-scope.md).
- [x] Compare the frozen property check against the release with a new confirmed gap. Retain an exact-format counterexample. Keep the cross-model result separate from the [Astra acceptance decision](evaluations/reports/v1.1.2.md).
- [x] Verify the Astra candidate in isolation and in two paired handoffs. Retain the Sol limitation and unverified reads. Reopen on recurrence in the supported workflow or a change in the target model.
