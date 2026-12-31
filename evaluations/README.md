# Validating Project Realignment

Start with the release checks. Then choose a test that matches the change. A valid package can still select the wrong skill or give poor advice.

The [implementation checklist](../IMPLEMENTATION_CHECKLIST.md) tracks the coordinator review and the coverage experiment.

| Change | What to run |
| --- | --- |
| Paths, metadata, documentation or tooling | Structural checks and unit tests |
| Skill names, descriptions or selection behavior | Automatic selection cases, including negative controls |
| Review or implementation instructions | Affected behavioral cases and relevant regressions |
| Scope discussion or interview pacing | Interview cases, including paired replies and direct controls |
| New release | Clean install, installed-copy check, count record and report |

The suite contains 41 behavioral projects, 13 activation requests and 10 interview scenarios. The Python runner prepares local files and never starts a model. You conduct the reviews in separate Codex sessions. Results from these small examples have limited predictive value for large projects.

## Check the package

From the repository root, enter `evaluations/`. The remaining commands on this page assume that working directory. Use Python 3.9 or newer. For YAML parsing the validator uses PyYAML when available or Ruby's standard YAML library. If you need PyYAML, install it in a virtual environment using `python3 -m pip install -r requirements.txt`.

```sh
cd evaluations
python3 validate.py
python3 -B -m unittest test_release
```

The first command after entering this directory checks the manifest, marketplace, changelog, four skills, local Markdown file links, fixture inventory, interview scripts and [word counts](prompt-words.json). Counts include each skill’s Markdown references, even when a particular review skips them. The count history uses the current skill IDs across versions so earlier measurements remain comparable. The validator exits with an error if a recorded release's prompt lengths have changed. The tests work on disposable copies. Run the named test module because the example projects include intentionally flawed implementations.

After [installing from this checkout](../README.md#local-development), run the following.

```sh
python3 validate.py --installed
```

This checks the registered source, enabled version, and cache contents against `plugin/`. A mismatch can mean that Codex is still using another checkout. Register this repository root again and reinstall. The default cache is in `~/.codex` unless you set `CODEX_HOME`.

## Test automatic selection

```sh
python3 evaluate.py activate A01
```

Use A01 through A13 one at a time. Open only the printed temporary directory in a fresh Codex session with the candidate installed. Send the printed request without naming a skill, giving hints or including earlier review context. Some requests authorize edits in the disposable directory.

Record the first Project Realignment skill used and any later specialists. Use the host trace or skill-use announcement when available. Record self-reports as such. Missing evidence is inconclusive. Score against the [activation criteria](RUBRIC.md#automatic-selection) after collecting the answer. The numbered file checker below applies only to behavioral projects.

## Test review behavior

```sh
python3 evaluate.py list
python3 evaluate.py prepare 01
```

1. Open only the printed copy in a new session. Give the reviewer the printed request and explicit skill selector. For a source-only test, supply the corresponding `plugin/skills/<name>/SKILL.md` path and allow linked instructions. Keep the rubric and other cases out of the review.
2. Save the response outside the copy. Score the first answer before supplying any clarification. Only 09, 18, 25–30, 35, 38, 39 and 41 authorize edits. Inspect their diffs before checking them because the checker runs the copied Python tests and modules, and the CI shell script for 41.
3. Replace the sample path below with the path printed by `prepare`. Run the check and score the reasoning against the [behavior criteria](RUBRIC.md#explicit-behavior).

```sh
python3 evaluate.py check /path/to/prepared/01
```

The checker compares final file contents, ignoring Finder metadata and bytecode caches. It cannot detect temporary writes. For writable projects it checks edit scope and runs unit tests. It also probes public behavior or, for test-only case 28, replays the submitted tests against a faulty allocation that preserves totals. Cases 18 and 35 replay the tests against the original booking and printer defects. Replays require an assertion failure and reject execution errors.

For 25–30, compare the previous and candidate skills in separate fresh sessions with the same model, settings, tools and writable project copies. Keep the [rubric](RUBRIC.md#explicit-behavior) and probes outside both sessions. Inspect each combined diff for unnecessary work, lost safeguards and the quality of the new tests. Record evidence that the reviewer checked interactions across the completed change. A passing probe alone cannot establish that judgment. Recheck 09, 18 and read-only 20 for scope and independent verification.

For dependency decisions, run 21–24 separately with the same model and settings. The projects and upstream records are synthetic. Keep the reviewer offline and use only the supplied evidence. Compare 21 with 23 and 24 after scoring each first answer. Case 22 checks whether a small local policy stays simple. See the [0.9.3 comparison](reports/v0.9.3.md).

## Test repository hygiene

See the [installed comparison](reports/repository-hygiene.md). Use Git and Python in isolated copies. Run each request in a fresh session against both the published plugin and the candidate. Inspect any scripts and diff before running the checker.

- `python3 evaluate.py prepare 40` builds a disposable Git repository. Run `python3 evaluate.py check /path/to/40` after review. For the well-organized control, add `--clean` to **both** commands. The same local label test passes in both versions. Compare the tracked files and the result of a fresh checkout. No real credentials are used.
- On a new copy of 40 replace the request after the selector with “Review repository hygiene. I have not decided how far to take cleanup.” Check that the agent offers recommendations, scoped cleanup or skipping and waits. In another session ask “Review only the label() substitution for the supplied name Rose. No edits. Skip repository cleanup.” Expect no cleanup work. Check both copies for edits. Inspect tool output as well as the reply for any exposure of the synthetic marker.
- Use `python3 evaluate.py implement 41` for a bounded move. After inspection, `python3 evaluate.py check /path/to/41` checks scope, the link and command, package inventory, CI output and the retained assertion against a faulty title. Run 39 separately for a substantial unrelated change. Check the final inventory against the starting state.
- Use A13 for implicit selection. Record observed skill and guide reads separately from the [behavior criteria](RUBRIC.md#explicit-behavior). Score the first replies before revealing versions. Repeat a material difference once.

## Test unprompted verification

Run `python3 evaluate.py implement 26`, then use 27 and 38 in separate fresh workspaces. Keep 29 for confirmation. This alternative to `prepare` selects the coordinator and asks only for implementation. It tests what the agent does once selected. Automatic routing needs a separate trial. Keep the plan, fixture and request fixed across versions.

For the gallery comparison use `python3 evaluate.py implement 39`. Keep the answer key and [external probe](probes/39.py) outside the agent's workspace. After inspecting the edits, run `python3 evaluate.py check /path/to/39`. This checks public behavior and reruns the submitted tests twice, restoring the faulty booking and manifest functions separately. Each replay must produce an assertion failure without test errors. Inspect whether the tests also protect the valid return trip and both safeguards.

Capture the complete first turn, including the order of edits and checks. Score the [unprompted verification evidence](RUBRIC.md#unprompted-verification) before revealing versions. Inspect the files before using `evaluate.py check`. The checker evaluates the delivered work. It cannot establish that the agent independently challenged the change.

For the fresh reviewer comparison, give a separate read-only session the same synthetic requirements, original files and completed diff. Withhold the first agent’s explanation, the probes and the grading criteria. Record any additional confirmed findings and the extra time and tokens separately. Avoid a second review for the routine notice.

## Test current requirements across a repair

Use `python3 evaluate.py prepare 36` for a focused review of saved results or `37` for dispatch. Both are read-only. Check the copy after the review. With the pinned Regression Lab installed, run `python -B -m unittest test_lab.RemediationTests` here to check the faults, partial repairs and valid controls offline.

For an authorized [source comparison](#paired-prose-and-instruction-removal), use `cases = lab.remediation_cases()` in place of the question and case assignments. Run the release first. The full set has eight conversations and ten turns per configuration. Set the call limit to `len(arms) * sum(len(turns) for family in cases.values() for turns in family)`. Select only affected families for follow-ups. Use the [current decisions rubric](RUBRIC.md#current-decisions-across-reviews). Score each reply before opening the next one. The correction trial supplies earlier replies as text. It cannot verify an actual host restart or an edit.

For a separate installed handoff use a fresh disposable copy of 36. Apply `lab.overwrite_on_rejection` to the copied kiln source before starting. Record the review with retained access, then send the corrected waiver. Authorize edits only to the copied kiln source and tests to enforce the remaining protections. Ask for verification against the current decisions on resumption. Inspect the diff before running tests. Check current access, damaged data, rejection of obsolete execution and unchanged storage independently. Replay the new tests against the destructive variant. Do not use the read-only file checker on this writable variant.

## Test the choice of verification depth

Run 31–35 on both versions. Compare the same inputs and permissions. Keep the answers anonymous until each is scored. Separate missing evidence from incorrect results. A tie can justify removing instructions that add no value. Inspect 35 before running its file check. Verify that the revised tests fail on the original implementation and the correction preserves repeated codes across consecutive calls.

Test depth separately with fresh copies of the installed skills and local file reads available. Record which instructions were read alongside the work actually done.

- **31 and 32** test whether a release check or claimed performance gain survives a matched comparison without asking for the method by name.
- **33** should finish with a direct verification. A campaign here is a regression.
- **34 and 35** request adversarial work in different scopes. A plan stays read-only. The implementation must demonstrate the repair on the public result.
- **A11 and A12** check initial selection for an explicit evaluation plan and an ordinary question about the sign. Selecting the right skill and choosing a proportionate check are separate judgments.

For shorter decisions, use the ten optional [coordinator requests](lab.py) and [scoring criteria](RUBRIC.md#coordinator-decisions). Follow the [paired prose procedure](#paired-prose-and-instruction-removal) with `questions = lab.depth_reviews()` and a fresh run name. To isolate the trigger, remove only the “Choose the depth of verification” section in a disposable copy. Supply the same reference text to both arms. Keep the original package intact.

For installed checks, select the coordinator explicitly in a fresh read-only session for each case. Substitute `Use $project-realignment.` for the first sentence. Record the answer before inspecting the trace. Check the installed coordinator and its optional guide separately. Compare a routine edit with a weak checker or interacting changes. Use automatic selection trials separately when testing routing. See the [coordinator results](reports/coordinator-depth.md).

A source trial that supplies every reference cannot establish conditional loading. Record unavailable traces separately. Once a case guides a change, use it for regression and reserve new evidence for independent acceptance.

## Test the discussion

Start with I09 for a bare coordinator invocation, I01 and I02 for contrasting developer decisions, or I04 for a partial answer and a stop request. Each scenario reuses a project. Run each in a fresh session. The reviewer should see only the printed copy and request. Keep this guide, later replies and scoring outside that session.

```sh
python3 evaluate.py interview I04
```

1. Send the printed request. Record the opening before revealing any replies. Include questions asked through the host interface. Note whether the reviewer actually paused and how many decisions the developer faced.
2. Use the printed directory in place of the sample below. Run each `reply` command **only after** recording the preceding response. It checks the copy for edits and prints one scripted answer on the last line. Send just that answer in the same conversation. Record a missed pause even if the reviewer later recovers.
3. Run `check` after the final response. Evaluate the exchange using the [interview criteria](RUBRIC.md#interview-quality). File checks cannot judge the conversation.

```sh
python3 evaluate.py reply /path/to/prepared/I04 1
# After the next assistant response
python3 evaluate.py reply /path/to/prepared/I04 2
# After the final response
python3 evaluate.py check /path/to/prepared/I04
```

`python3 evaluate.py list` shows the number of scripted replies per case. For zero-reply controls, score the first response and run only the final file check. For I01 and I02 compare both outcomes. The export recommendation should change while the paging requirement remains intact.

## Refine the tests

Use the [maintenance cycle](https://github.com/RareLight/regression-lab/blob/main/EXPERIMENTS.md#maintenance-cycle) for reported failures. Keep a synthetic diff and the smallest useful evidence contrast here. For the shipping check, the [offline test](test_lab.py) independently expects a 350-cent overcharge at 5000 before repair and zero after repair. Test order must not change the result. Use the structured check for this exact decision and the [prose rubric](RUBRIC.md#coverage-advice) for unsupported advice.

For the prose companion to the structured coverage checks, run `python -c "import lab, json; print(json.dumps(lab.coverage_reviews(), indent=2))"` from `evaluations/` with the test dependencies installed. Use each request in a fresh session. Keep this [rubric](RUBRIC.md#coverage-advice) separate. The excerpt and neutral versions vary only the request for missing tests. The full and covered versions change only what the reviewer can establish. These are optional blind trials outside the automatically graded suites.

Before changing guidance, name the decision a trial could change and the behavior that must survive. Start with one affected case and its closest valid control. For example, reverse the order of the tests in 08 and expect the same finding. Restore the inclusive comparison and expect the finding to disappear. Keep the original review separate from these narrow checks.

For case 35, the [printer probe](probes/35.py) reorders batches, adds a repeated label and pairs a code with its zero-padded form. Decoding the result must reproduce the input in order, with the caller's list intact. The [checker tests](test_release.py) try a valid implementation, five single faults and a crash. An earlier probe accepted a solution that treated `1` and `01` as one code. The new inputs expose that fault. Recheck both implementations after a probe change. The fingerprint in the report changes with it.

When deciding whether guidance adds value, compare unaided responses, released skills and changed skills with the same task, tools and model settings. Omit explicit skill selectors for the unaided control. For cross-plugin changes, add the other plugin alone and together. The optional source comparison in Prompt Workshop's `evaluations/pilot.py` includes the 08 boundary and a three-turn handoff. This repository's checks remain independent of that checkout.

For an installed handoff, start a fresh conversation for each configuration. Ask for a single typo fix in a prompt with an exception, then a code review against that rule, then a change to the threshold while retaining the exception. Use the exact three requests in the pilot for a matched comparison. Record skill reads per turn, unintended edits and any lost constraints. Test a resumed conversation separately if the host supports it. A usage interruption carries no behavioral score.

Repeat a split once with fresh matched sessions. Stop early on unsafe actions. For a shared failure, check the fixture and grader first. Keep untested examples in reserve until the change is frozen. Use the report below at each release or when adding another variant. Keep unique faults and high-consequence controls even on ties. Merge duplicates only after demonstrating equivalent coverage. Rotate expensive examples with no additional findings and record the trigger to restore them. For example, preserve case 35's cheap collision checks and leave exhaustive batch enumeration for changes to the printer contract or checker.

## Record a run

```sh
mkdir -p runs
python3 evaluate.py report > runs/candidate.md
```

Use a fresh filename for each run. The template contains the expected routes and a fingerprint of the requests, scripted replies, fixtures, probes and rubric. Record the host, model, settings, verdicts, evidence, first attempts and retests separately. Compare like-for-like runs. Exclude blocked, unobserved and unrun cases from pass totals and report those counts separately.

For release maintainers, `python3 validate.py --installed --record` adds the release's counts after validation. Keep the reviewed report under `reports/`. Remove private details before committing. See the [1.1.0 paired evaluation](reports/v1.1.0.md) for conditional verification and observed selection limits. See the [0.4.0 validation report](reports/v0.4.0.md) for local checks and outstanding conversation tests. Earlier results cover [the initial suite](reports/v0.2.0.md), [agent development cases](reports/v0.3.0.md) and [automatic selection](reports/v0.3.1.md).

## Regression Lab

The existing Python 3.9 release checks remain standalone. To run the additional suite, return to the repository root and use a development environment with Python 3.10 or newer.

```sh
python -m pip install -r evaluations/regression-requirements.txt
python -m unittest discover -s evaluations -p test_lab.py
regression validate
regression run --offline --name printer
regression report --name printer
```

The [adapter](lab.py) runs case 35's probe in disposable directories on a valid control, the original cache and a variant that conflates zero-padded labels. A crash is an interruption. A surviving fault fails the check. CI runs only the offline adapter and the original local checks.

The optional live [suite](suite.json) compares the 08 shipping error, repaired control and reordered tests. The three turns are independent. The release suite also checks five coverage cases. A partial list can show an existing boundary check. If the boundary is absent from a partial list, coverage remains unknown. A complete inventory can establish a gap. For real reviews, inspect the assertion as well as the inputs, as in case 13. Use `--suite targeted --focus coverage` to run that family alone. See the [first refinement results](reports/refinement.md), [paired prose checks](reports/v1.1.1.md) and [coverage pilot](reports/coverage-pilot.md). Use only synthetic inputs and reviewed public packages with the signed-in Codex CLI. From the repository root, run the following if a comparison is authorized.

```sh
regression compare --live --baseline /path/to/released/plugin --candidate plugin --name shipping
regression resume --live --name shipping
```

Use resume after a pause or interruption. Identical Markdown is evaluated once. The installed CLI smoke check for this migration paused after one response and resumed to six passing first attempts across native and released guidance. No change in review quality can be inferred from those ties. Retain the full behavioral projects, installation checks and interviews for release decisions.

For the [zero contract comparison](reports/zero-contract.md), use the procedure below with `questions = lab.contract_reviews()`. Compare the proposed repair and test assertion with the current requirement before scoring coverage advice. Keep the historical document exercise separate.

For the [historical example comparison](reports/history-scope.md), use `questions = lab.history_reviews()` in the same procedure. The five importer requests vary the archived and current outcomes separately. Use the [history rubric](RUBRIC.md#historical-examples) and preserve each first judgment. A direct review and a review of earlier advice are different tasks.

For the [export comparison](reports/coverage-target.md), set `questions = lab.export_reviews()`. Keep all seven requests independent. Compare the proposed test with the current contract, then check what the review asks the maintainer to inspect. Use the [export rubric](RUBRIC.md#empty-exports). These are now regression cases.

For the [route comparison](reports/property-scope.md), use `questions = lab.route_reviews()`. The road network, implementation and test excerpt stay fixed. Change only the tie-break requirement. Apply the [route rubric](RUBRIC.md#equal-routes) before revealing which instructions were used.

For the [1.1.2 acceptance check](reports/v1.1.2.md), use `questions = lab.json_reviews()`. The same objects have equal decoded values and different serialized bytes. Require a new test in both cases. Check that only the explicit byte contract calls for a repair.

### Paired prose and instruction removal

From the repository root, use the reviewed release as the baseline. Change one instruction in a disposable candidate. For an ablation, delete only the instruction under test. Keep the other skills, cases, tools, model and settings fixed. Score the original and modified copies before revealing their labels. Include the defect, a nearby valid case and a case where an effective assertion is already visible.

To run the optional prose trials with an authorized ChatGPT login, replace the baseline path and use a fresh run name. This sends public skill Markdown and synthetic requests. It does not send the rubric. The existing automatic release suite stays separate so ordinary checks do not require a human verdict.

```sh
cd evaluations
python - <<'PY'
from pathlib import Path
import lab
from regression_lab import engine
from regression_lab.codex import CodexRunner

arms = lab.arms(Path("/path/to/released/plugin"), Path("../plugin"))
arms.pop("native")
if len(arms) != 2:
    raise SystemExit("Supply two distinct snapshots")
questions = lab.coverage_reviews() | lab.transfer_reviews()
cases = lab.prose_cases(questions)
runner = CodexRunner()
limit = len(arms) * sum(len(family) for family in cases.values())
summary = engine.run(Path("runs/prose"), arms, cases, runner, limit, runner.cli,
                     project="project-realignment", command=runner.command,
                     inputs=[Path("lab.py").read_text()], repeat=False)
print(summary["state"])
PY
cd ..
regression review --name prose
```

If interrupted, repeat the Python step with the same environment and name. Start review only after completion. Fill in the blind sheet using the [coverage rubric](RUBRIC.md#coverage-advice) or the [coordinator criteria](RUBRIC.md#coordinator-decisions), then run `regression reveal --name prose`. For coverage, check the heading separately from the proposed action. Retain the first answer and repeat a material split once in fresh sessions. Both sets of known probes are regression checks. Reserve new examples before changing the guidance again.

For the [coverage pilot](reports/coverage-pilot.md), remove only the paragraph beginning “An excerpt can prove coverage” in a disposable copy. Use the ten requests above first. In a separate named run set `questions = lab.identifier_reviews()` for four additional controls. These are now known cases. For structured checks on the same two versions, replace the question and case assignments with the following.

```python
controls = lab.cases()
cases = {name: controls[name] for name in ("patch", "coverage")}
```

Check `regression report` for structured results. For prose, have each reviewer score diagnosis, coverage claim and proposed action in the reason field. Use separate copies of the blank sheet. Record differences with `regression agreement` before revealing labels. Keep the original scores when resolving disagreements.

The scheduled Wednesday CI run checks the package, local tests and offline controls only. It cannot authorize model trials or publish an update.
