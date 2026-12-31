# Project Realignment release history

## 1.2.0

- The coordinator adds an optional repository hygiene check for general reviews and substantial changes. It distinguishes tracked artifacts from hidden source files, protects intentional layouts and asks before expanding cleanup. See the [1.2.0 comparison](evaluations/reports/repository-hygiene.md).

## 1.1.3

- The coordinator now asks for a separate review of the full diff and a fresh counterexample after consequential changes. Routine edits retain a direct check. See the [implementation-only comparison](evaluations/reports/unprompted-verification.md) for the observed gains and remaining test gaps.
- The coordinator checks linked values and downstream safeguards and retains regression tests for confirmed fixes. The [release evaluation](evaluations/reports/v1.1.3.md) covers the tied primary comparison and the gain on one repeat.

## 1.1.2

- Code Review asks whether an existing test checks the current requirement and leaves unknown outcomes open.
- Reviewers check that a proposed assertion allows other valid outputs. See the [Astra comparison and remaining Sol limitation](evaluations/reports/v1.1.2.md).

## 1.1.1

- Code Review distinguishes an unverified test inventory from a confirmed gap in both the heading and the recommended action. See the [paired evaluation](evaluations/reports/v1.1.1.md).
- Added checks for partial inventories, visible tests and repaired code. The coordinator and other specialist instructions are unchanged.

## 1.1.0

- The coordinator can compare a candidate with its baseline, challenge the checks, and refine authorized changes. It selects this workflow on request or when the evidence could change a consequential decision. Routine work keeps a focused check.
- Added five behavioral projects and two automatic selection controls, including a test replay against the original printer defect.

## 1.0.0

- The plugin and coordinator now use `project-realignment`. The specialists use `architecture-review`, `code-review` and `invariant-scope-review`. The local catalog is `project-realignment-local`.
- Existing installations and saved selectors need a [one-time migration](README.md#moving-from-0x). The review instructions are unchanged apart from names and links.

## 0.9.4

- The coordinator checks what each change supersedes and reviews the combined diff against the original baseline before closing implementation.
- Code Review traces dependent assumptions and side effects, checks individual results behind totals and can try a plausible fault in a disposable copy when permitted.
- Added six implementation cases covering redundant work, reuse, failed replacement, allocation tests, repeated writes and necessary replay tracking.

## 0.9.3

- Architecture Review now weighs replacing costly custom infrastructure against keeping or simplifying it. It checks required behavior and upstream maintenance separately and identifies evidence needed before adoption.
- Added four review cases covering a credible replacement, a small local rule, uncertain maintenance and a platform-specific loss of data.

## 0.9.2

- Aligned the version with Prompt Workshop for the bundled RareLight marketplace release. The skills and publisher details are unchanged from 0.4.1.

## 0.4.1

- Added RareLight as the publisher and linked the project website and privacy notice in the plugin details.

## 0.4.0

- Moved to a portable plugin manifest and added matching light and dark compass icons.
- General reviews now open with a brief, project-specific discussion before prioritizing changes. A bare invocation starts this workflow. Focused reviews, settled plans and noninteractive requests stay direct.
- Domain & Scope guides one decision at a time, adapts to partial answers and carries corrections into the review. The other skills use confirmed constraints and surface relevant contradictions.
- Added scripted interview evaluations, including paired outcomes for the same project, plus checks for read-only turns and reporting.

## 0.3.2

- Published the four existing skills as a standalone project under AGPL-3.0-only. Skill names, instructions and invocation remain unchanged.
- The repository root hosts the marketplace. Codex installs only the contents of `plugin/`, keeping contributions, evaluation fixtures and reports separate.
- Added installation, contribution, style and validation guidance. Updated the release checks for a self-contained checkout.

## 0.3.1

- Clarified how the coordinator handles user preferences, project instructions, and historical evidence. Refined skill descriptions to distinguish focused reviews from coordinated work.
- Added activation cases, reusable release validation, and a report template to the separate evaluation suite.

## 0.3.0

- Trace inherited requirements to independent evidence and reconcile competing terms with actual user workflows.
- Review fixes across subsystems, unresolved dependencies, migration exit conditions, procedural overhead, and lifetime ownership costs.
- Check test expectations against requirements, seek counterexamples, and weigh new evidence before reversing earlier decisions.
- Bound remediation to the agreed work and update documentation only when requested or needed for accuracy. Added ten agentic development cases to the separate evaluation suite, including an executable check for unrelated edits.

## 0.2.0

- Trace historical workarounds and interacting costs, including build and agent workflows. Assess missing structure, justified complexity, and the cost of future changes.
- Separate product decisions from behavior-preserving work. Compare total costs and connect each proposed benefit to a baseline and verification step.
- Consolidate specialist findings, reconcile previous plans with current commitments, and distinguish limits on reported findings from limits on evidence gathering.
- Added ten behavioral evaluations and a scoring guide to the archive, separate from the installed skills.

## 0.1.2

- Renamed the plugin to **Project Realignment** across Codex, prompts, and documentation. Existing plugin and skill identifiers remain stable.

## 0.1.1

- Restored the plugin manifest and corrected marketplace and documentation paths for the flattened Project Realignment archive.
- Documented how to re-register a moved archive and update the separate Codex user installation. Skill instructions are unchanged.

## 0.1.0

- Introduced the five-stage workflow with read-only assessment and planning by default, plus authorized implementation and verification.
- Added an independent architecture review for systemic complexity and refactoring tradeoffs.
- Adapted the domain and code review prompts for standalone use inside the plugin. Existing personal skills remain independent.
