# Project Realignment

**[1.2.0](https://github.com/RareLight/plugin-marketplace/releases/tag/project-realignment-v1.2.0)** · [Download ZIP](https://github.com/RareLight/plugin-marketplace/releases/download/project-realignment-v1.2.0/project-realignment-v1.2.0.zip) · [Evaluation report](evaluations/reports/repository-hygiene.md)

Project Realignment reviews project scope, architecture and code. It helps you decide which requirements still matter, where complexity has accumulated and which changes are worth making. When fixes interact or existing tests could miss a defect, the coordinator can use [adversarial testing](#when-to-compare-alternatives) to compare alternatives and catch regressions.

**A general review is read-only.** It starts with a short discussion about what the project needs to support. Your answers shape the prioritized plan you get in chat. Implementation starts only when you explicitly request it. A healthy project can come back with no recommended changes.

**New in 1.2.0 · Repository hygiene.** General reviews briefly check the layout, tracked files and ignore rules. After substantial implementation the check covers clutter introduced by that work. A focused review skips unrelated cleanup. The [hygiene guide](plugin/skills/project-realignment/references/hygiene.md) loads when requested or when there is a material concern.

> Review repository hygiene. Check what a fresh checkout would contain and whether our build outputs belong in Git. Recommendations only.

If cleanup would help and you have left the decision open, the coordinator offers recommendations, cleanup of the named items, or skipping. Explicit read-only instructions and prior decisions take precedence. The coordinator should preserve intentional layouts, user work, fixtures and history.

[Install](#install) · [Choose a review](#choose-a-review) · [Contribute](CONTRIBUTING.md) · [Validate](evaluations/README.md) · [Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md)

## Install

Upgrading from 0.x? Follow the [migration steps](#moving-from-0x) first.

For ChatGPT, see the [RareLight marketplace](https://github.com/RareLight/plugin-marketplace#readme). For Codex, choose one installation method below. Both use Git and a Codex CLI with `codex plugin` support. This skills-only plugin needs no separate runtime.

### Published version

Add the shared marketplace once, then install Project Realignment.

```sh
codex plugin marketplace add RareLight/plugin-marketplace
codex plugin add project-realignment@rarelight
codex plugin list --marketplace rarelight --json
```

Check that `project-realignment@rarelight` is installed and enabled. Open a fresh Codex chat in the project you want to review and select **Project Realignment**.

### Local development

To test changes from source, register a checkout as its own marketplace.

```sh
git clone https://github.com/RareLight/project-realignment.git
cd project-realignment
codex plugin marketplace add "$PWD"
codex plugin add project-realignment@project-realignment-local
codex plugin list --marketplace project-realignment-local --json
```

Check that `project-realignment@project-realignment-local` is installed and enabled. Keep the checkout in place and open a fresh Codex chat. If you move the checkout, register it again from the new location.

### Moving from 0.x

Version 1.0.0 changed the plugin ID, the checkout marketplace ID and all four skill IDs. The display names stayed the same.

1. Before updating, find your old Project Realignment entry with `codex plugin list --json`. Run `codex plugin remove PLUGIN@MARKETPLACE` using that entry’s full ID.
2. For a local checkout, use `codex plugin marketplace list` to identify the old checkout catalog. Remove just that registration with `codex plugin marketplace remove NAME`, pull the update and repeat the three Codex commands under [Local development](#local-development). For the shared RareLight catalog, run `codex plugin marketplace upgrade rarelight` and `codex plugin add project-realignment@rarelight`.
3. Update saved prompts and automations using the selectors below. Start a fresh chat.

## Try a review

Invoke **Project Realignment** on its own for a guided review. After inspecting the project, the coordinator summarizes its understanding and pauses for your input. Expect one question if the scope is clear, or a short round of two to four decisions. For example, a review of a library app might start here.

> **Does the export still need to work offline?** The local reader keeps a complete scan available when the catalog service is down.

You can confirm several answers together, correct an assumption, explore one exception or say “continue with what we know.” Unresolved choices stay conditional. Returning reviews reuse confirmed decisions. Focused code and design reviews and verification of an agreed plan skip the general interview. For a single response, add “No questions. State your assumptions.”

You can also start with one workflow you know well. For example, a team has added retries in a network client and again in the calling application. Each layer looks reasonable on its own. Together, they might make nine requests against a three-request budget.

> Review our refresh workflow from the user action through the provider call. Check which retry guarantees we actually need. Rank the smallest worthwhile changes and tell me how to verify them. Keep this read-only.

The coordinator can clarify requirements, trace the design, plan remediation, implement authorized changes, and verify the outcome. It skips stages you've already settled. It should explain what to preserve, which decisions need your input, and how to check whether a change helped.

During implementation, the coordinator looks for work each change makes obsolete. It then reviews the combined changes against the original baseline. Code Review checks when prior results remain valid, what happens to saved state on failure and whether tests catch plausible errors even when totals still match. A test excerpt can show that an assertion exists. If coverage is uncertain, ask what to verify before requesting a new test.

## When to compare alternatives

The coordinator chooses how much verification to do based on the decision at stake. These examples illustrate the difference.

| Request | What to expect |
| --- | --- |
| “Verify the new sign title. Keep the return instructions unchanged.” | A focused check of both lines is enough. |
| “Grouping and an index together halved report time. Are both worth keeping?” | The coordinator can automatically compare grouping alone with grouping plus the index under the same workload. That isolates the benefit of maintaining the index. |

You can also request [adversarial evaluation](plugin/skills/project-realignment/references/adversarial.md) explicitly. This is useful when a passing test could hide a defect.

```text
$project-realignment:project-realignment
Run an adversarial review of our export changes. Compare the baseline
and candidate using synthetic data. Verify the imported records, including
duplicates and leading zeros. Stay read-only and report any untested claims.
```

For authorized implementation, the coordinator can fix the demonstrated cause, keep a regression test and repeat nearby checks. If results vary, it can bound repeated trials and reserve unseen cases for a final check. The host supplies the tools and permissions. A request for a plan or review alone leaves the project unchanged.

## Choose a review

| Choose this skill | Codex selector | When you want to know |
| --- | --- | --- |
| [Project Realignment](plugin/skills/project-realignment/SKILL.md) | `$project-realignment:project-realignment` | What should we tackle first across scope, architecture, and code? |
| [Domain & Scope](plugin/skills/invariant-scope-review/SKILL.md) | `$project-realignment:invariant-scope-review` | What must the product support? Which assumptions are unconfirmed? |
| [Architecture Review](plugin/skills/architecture-review/SKILL.md) | `$project-realignment:architecture-review` | Would a simpler design reduce the cost of future changes? |
| [Code Review](plugin/skills/code-review/SKILL.md) | `$project-realignment:code-review` | What could break in this implementation or patch? Which tests are missing? |

**Considering a dependency?** Ask Architecture Review what code a library could retire, what your team would still own and what evidence would justify switching. It checks project health separately from whether the library preserves required behavior. A small, stable local rule may be cheaper to keep.

**Resuming a plan?** Select the coordinator explicitly. In [1.1.0 activation testing](evaluations/reports/v1.1.0.md#routing-and-refinement), Codex handled the request to resume remediation as a direct coding task and skipped the coordinator. Give it the plan and the precise boundary for edits.

```text
$project-realignment:project-realignment
Implement only step 1 of PLAN.md. Preserve the public API, run the regression
tests, and verify the expected improvement. Leave other steps untouched.
```

## Update or remove

Use the same source you installed from. Open a fresh chat after updating.

| Source | Update | Remove |
| --- | --- | --- |
| Shared marketplace | Run `codex plugin marketplace upgrade rarelight`, then `codex plugin add project-realignment@rarelight`. | `codex plugin remove project-realignment@rarelight` |
| Local development | In the checkout, run `git pull --ff-only`, then `codex plugin add project-realignment@project-realignment-local`. | `codex plugin remove project-realignment@project-realignment-local` |

Removal leaves your checkout intact. If you no longer need its local catalog, run `codex plugin marketplace remove project-realignment-local`.

## Contribute

See the [engineering principles and style guide](CONTRIBUTING.md) and [validation instructions](evaluations/README.md). Reports of incorrect skill selection, unnecessary rewrites, and missed constraints are especially helpful. Share a small anonymized example and the outcome you expected.

## License

Copyright © 2026 RareLight. Licensed under the [GNU Affero General Public License, version 3 only](LICENSE) (`AGPL-3.0-only`).
