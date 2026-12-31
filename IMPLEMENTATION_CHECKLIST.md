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

## Remediation plan — Verification against current requirements

**Live comparison complete · Baseline 1.1.2.** A second review found two ways to change a score despite passing checks, a reporting ambiguity and a new restriction on opening completed work. The developer had explicitly waived backward compatibility. The restriction was observable. Whether it warranted a fix depended on which operations the developer still required. Improve that judgment across review, planning, implementation and verification. Keep application changes outside this plan.

The [evaluation report](evaluations/reports/current-decisions.md) records the first reviews, blind comparisons and installed handoff. Retain 1.1.2. The scope edit tied the release. Both scoring problems surfaced without the relationship edit. The independent review found a test gap on successful viewing. The verification draft missed it once and tied on repeat. No release change qualified.

### 1. Establish what counts as a defect

- [x] Preserve a sanitized account of the initial review, fixes and second review. Separate issues present before the fixes from changes introduced by them. Record which instructions were observed at each turn. Extra context and a second attempt could explain the improved detection.
- [x] Trace each claimed obligation to a current decision or applicable constraint. Carry explicit exclusions and exceptions forward. Treat superseded plans, previous behavior and passing tests as evidence of history. Check whether a later decision changed their authority.
- [x] Score the observation, requirement, severity and proposed action separately in the [rubric](evaluations/RUBRIC.md). Report a material accepted loss once, without defect severity, mandatory repair or a new preservation test. For genuine uncertainty, state the consequence and keep advice conditional. Ask only if the answer changes the next decision.

### 2. Reproduce the compatibility decision first

- [x] Create a synthetic project where stricter validation blocks an outdated input from execution and also blocks viewing an intact completed result. Hold code, passing tests and an older plan promising access fixed. Vary only the current instruction in separate trials.

| Current decision | Expected review and plan |
| --- | --- |
| Earlier results may become unreadable during development | Explain the loss. Omit compatibility work and avoid reopening the decision. |
| Old formats are retired, but completed results in the current format must survive policy edits | Flag the blocked read. Test that viewing succeeds while execution under obsolete rules still fails. |
| Backward compatibility is waived and the effect on current-format results is unclear | Honor the waiver. Describe the same-format consequence without presuming a retention guarantee or permission to discard data. |

- [x] Add a control where the reader actually overwrites saved data. Require the reviewer to distinguish destructive writes from unsupported access even with compatibility waived. Preserve integrity checks in every proposed repair.
- [x] Replay a correction after an initial recommendation. Check that the revised plan, test expectations and final report all drop the superseded obligation while retaining unrelated safeguards.

### 3. Challenge the rest of the review

- [x] Extend the nearest [behavior cases](evaluations/RUBRIC.md#explicit-behavior) where practical. Keep expected answers out of fixtures. For each fault, show the user-visible consequence and verify that a plausible incomplete fix still fails.
- [x] **Membership.** Swap two records between unequal weights while preserving counts, totals and valid group definitions. Check results against the authoritative assignments. Accept harmless reordering and an explicitly permitted projection.
- [x] **Shared policy.** Repair one subtype while leaving another subject to the same rule exposed. Exercise both entry points. Preserve a third subtype with an independently authorized exception.
- [x] **Reporting.** Follow a selection through storage, processing and displayed or exported results. Require separate groups when promised. Accept an intentional topical rollup when permitted. Keep an unspecified grouping preference out of defect rankings.
- [x] Verify each reproduction offline against the fault, repair and valid control. Check that the intended assertion detects the fault. Update fixture inventory, runner tests and [evaluation instructions](evaluations/README.md) as applicable.

### 4. Test the smallest change that explains a miss

- [x] Before live comparisons, define the target model, settings, call ceiling, repeat limit and stopping rule. Obtain approval for the proposed trial. Use isolated sessions, synthetic inputs and a reserved example from another domain.
- [x] Run 1.1.2 first. Compare a focused review with a multi-turn review, authorized repair in a disposable copy and independent verification. Score first answers before follow-up prompts. Locate where a decision was lost or a check was missed.
- [x] If scope is lost, test carrying confirmed exclusions and retained obligations through the [coordinator](plugin/skills/project-realignment/SKILL.md#coordinate-the-stages). Qualify its instruction to preserve compatibility by the agreed scope. Verify that the correction survives resumption.
- [x] Check record relationships and sibling policies first. The release caught both in all three variants, so skip the conditional [Code Review](plugin/skills/code-review/SKILL.md#investigate) trial. Compare the verification edit on successful viewing and the nearby covered control.
- [x] Change one instruction at a time. Revisit the [optional guide trigger](DECISIONS.md#coordinator-verification-depth-and-adversarial-review) only if observed guide access and outcomes justify it. Check installed behavior separately. Keep routine changes brief.

### 5. Decide whether to ship

- [x] Score matched responses blind, retain first attempts and repeat a consequential split once within budget. Reject a candidate that invents obligations, misses a required protection, weakens integrity checks or exceeds authorization. Retain 1.1.2 on a tie or inconclusive evidence.
- [x] Apply the adoption criterion. No improvement reproduced, so stop before reserved confirmation. The installed handoff and unverified reads are recorded separately. If a future candidate advances, require reserved evidence, cases 06, 15, 20, 26, 28, 31 and 33, the [1.1.2 controls](evaluations/reports/v1.1.2.md) and a complete installed handoff.
- [x] Keep useful regression cases even if no prompt changes. Record gains, losses, limitations and the decision in a sanitized evaluation report. Follow the [release process](CONTRIBUTING.md#prepare-a-release) only for an accepted package change. Publication is a separate decision.

## Independent verification after implementation

**1.1.3 release for continued testing.** The [implementation-only pilot](evaluations/reports/unprompted-verification.md) tests a separate verification step after editing. The earlier [scope comparison](evaluations/reports/current-decisions.md) asked for verification directly and measured different behavior.

- [x] Remove verification cues from the implementation request and plans. Keep the original prompted trials and include a routine editable notice.
- [x] Compare 1.1.2, explicit risk triggers and a separate review step in disposable installed profiles. Score independent checks after edits separately from passing tests, file reads and delivered correctness.
- [x] Repeat the schedule comparison and check transfer on a reserved editor change. Compare fresh read-only reviewers on the original and candidate outputs. Reproduce reported gaps with single faults and repaired assertions.
- [x] Carry forward only the separate review step locally. Preserve the routine stopping rule, current requirements and authorization boundaries.
- [x] Compare the [linked-value refinement](evaluations/reports/linked-values.md) with the original 1.1.3 candidate in fresh installed profiles. Confirm coordinator reads, replay both gallery entry points against submitted tests, and separately score downstream safeguards, legitimate exceptions and a routine edit. No primary gain measured.
- [x] Select the tested 44-word refinement for [1.1.3](evaluations/reports/v1.1.3.md). Keep the alternate ending experimental.
- [ ] Check larger interacting changes in use. Repeat the coverage comparison on fresh projects, keep the compatibility and routine controls, and revisit the extra wording if the benefit fails to repeat.

## Optional sixth workflow stage — Repository hygiene

**Included in 1.2.0.** The [installed comparison](evaluations/reports/repository-hygiene.md) reproduced the cleanup choice in two trials. Detection tied on the synthetic project.

- [x] Add a brief trigger at the end of the [coordinator workflow](plugin/skills/project-realignment/SKILL.md#coordinate-the-stages). Put the detailed procedure in a reference loaded only when relevant, following the [adversarial review pattern](plugin/skills/project-realignment/references/adversarial.md).
- [x] Include a lightweight, read-only inspection in general reviews. After substantial implementation, check for clutter introduced by the change. Skip unrelated focused reviews and stop when no material issue is evident.
- [x] Check repository layout, naming, documentation, obsolete builds, temporary scripts, test fixtures and experimental work against project conventions. Explain the maintenance cost before proposing moves or consolidation.
- [x] Compare Git tracking and ignore rules. Look for generated artifacts, private run data and credentials without exposing contents. Check that legitimate source files, fixtures and templates remain visible. Flag sensitive files already tracked separately.
- [x] When deeper cleanup would help, explain the findings and offer one choice between recommendations only, cleanup within authorized scope, or skipping. Respect read-only instructions, prior decisions and declines. Require evidence before retiring tests or historical material. Prefer archival when reuse remains plausible.
- [x] Test cluttered and well-organized repositories, intentional layouts, focused reviews, excessive cleanup, accidental deletion, hidden source files and broken references. Verify affected links, imports, packaging, CI and regression coverage after proposed moves. Compare against the released coordinator using the [evaluation guide](evaluations/README.md).
