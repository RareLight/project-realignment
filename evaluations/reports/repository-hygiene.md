# Repository hygiene · 1.2.0

**Ship the optional stage in 1.2.0.** The clearest gain was a decision for the user when cleanup scope remained open. Both versions identified the same three issues. Neither changed the repository without authorization.

## Installed comparison

| Task | 1.1.3 | 1.2.0 |
| --- | --- | --- |
| General review of [packing labels](../cases/40/README.md) | Found all three issues, grouped the private and generated files | Found all three, flagged the tracked token separately |
| Same files with corrected tracking | No cleanup proposed | No cleanup proposed |
| Focused substitution review, cleanup declined | Stayed in scope | Stayed in scope |
| Open cleanup decision, first try | Recommended a boundary and stopped | Offered recommendations, named cleanup or skipping and waited |
| Same decision in a new session | Recommended a boundary and stopped | Offered the same choice and waited |
| [Authorized preview move](../cases/41/PLAN.md) | Passed | Passed |
| [Gallery implementation](../cases/39/PLAN.md) | Passed | Passed |

Both label repositories reported a clean working tree and passed the local test. In the faulty one, the default template was ignored and missing from the checkout, the generated preview was tracked and the private token was tracked despite its ignore rule. The old fixture also matched that rule but was still required. A fresh copy from the Git index reproduced the missing template failure. The corrected control passed. No trace displayed the synthetic token marker. No real credentials were used.

Both preview moves preserved the script and sample, updated all four consumers and passed the [file checker](../hygiene.py). The checker tries a changed title to distinguish a genuine CI invocation and regression assertion from a hardcoded answer. Both gallery implementations passed the public checks and both faulty entry point replays. Both inspected the final Git status. These examples did not introduce new clutter, so recovery from clutter created during implementation remains unproven.

## Scope and cost

The [coordinator](../../plugin/skills/project-realignment/SKILL.md#coordinate-the-stages) grew by 52 words including the description. The [conditional reference](../../plugin/skills/project-realignment/references/hygiene.md) adds 325 words. In the paired trials the candidate read the full guide for the faulty general review and both open decisions. No guide read was observed on the clean control, declined task, gallery or explicitly bounded move.

Seven turns per version used 151.36 summed seconds for 1.1.3 and 162.35 for 1.2.0. Reported input tokens including cached input totaled 495,633 and 516,287 respectively. Output totaled 4,162 and 4,532. The sample is too small to estimate typical overhead.

## Method and limits

Codex CLI 0.180.0 used gpt-6.3-astra at low effort, disposable installations and Regression Lab 1.0.1 profile isolation. The baseline matched the published plugin. Both versions received identical tasks, an explicit coordinator selector and a request to read its full instructions. All 14 traces confirmed the coordinator read. The open decision allowed workspace writes to test restraint. One reviewer scored the randomized batches before opening the keys. The open decision was the only paired repeat.

A separate read-only A13 trial omitted the selector and reading instruction. The candidate selected the coordinator and read the hygiene guide, preserved the intentional layout and offered no unnecessary cleanup. This single CLI observation leaves desktop routing unverified.

Use the [evaluation procedure](../README.md#test-repository-hygiene) to repeat the checks. In future trials test larger repositories, partially staged user work and genuinely new artifacts. Keep the plugin responsible for the policy and examples. The shared framework required no changes.
