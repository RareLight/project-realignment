# Project Realignment

**1.1.0** • Skills-only plugin for reviewing software projects

After many rounds of development, Project Realignment helps you decide which requirements still matter, where complexity has accumulated, and which changes are worth making.

**A general review is read-only.** It starts with a short discussion about what the project needs to support. Your answers shape the prioritized plan you get in chat. Implementation starts only when you explicitly request it. A healthy project can come back with no recommended changes.

[Install](#install) · [Choose a review](#choose-a-review) · [Contribute](CONTRIBUTING.md) · [Validate](evaluations/README.md) · [Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md)

## Install

The [RareLight marketplace](https://github.com/RareLight/plugin-marketplace) bundles a verified copy of [this package](plugin/plugin.json) so you can preview it before installing. To use a local checkout, follow the steps below.

You need Git and a Codex CLI with `codex plugin` support. The plugin uses Markdown instructions and requires no additional server, API key, or Python environment.

Clone the repository where you want to keep it. Run the following from a terminal.

```sh
git clone https://github.com/RareLight/project-realignment.git
cd project-realignment
codex plugin marketplace add "$PWD"
codex plugin add project-realignment@project-realignment-local
codex plugin list --marketplace project-realignment-local --json
```

Look for `project-realignment@project-realignment-local` with `installed` and `enabled` both set to `true`. Open a fresh Codex chat **in the project you want to review** and select **Project Realignment**.

The local marketplace tracks the checkout directory. Keep it in place. If you move it, repeat the marketplace and installation commands from its new location.

### Moving from 0.x

Version 1.0.0 changes the plugin ID, the checkout marketplace ID and all four skill IDs. The display names and review behavior stay the same.

1. Before updating, find your old Project Realignment entry with `codex plugin list --json`. Run `codex plugin remove PLUGIN@MARKETPLACE` using that entry’s full ID.
2. For a local checkout, use `codex plugin marketplace list` to identify the old checkout catalog. Remove just that registration with `codex plugin marketplace remove NAME`, pull the update and repeat the three Codex commands under [Install](#install). For the shared RareLight catalog, run `codex plugin marketplace upgrade rarelight` and `codex plugin add project-realignment@rarelight`.
3. Update saved prompts and automations using the selectors below. Start a fresh chat.

## Try a review

Invoke **Project Realignment** on its own for a guided review. After inspecting the project, the coordinator summarizes its understanding and pauses for your input. Expect one question if the scope is clear, or a short round of two to four decisions. For example, a review of a library app might start here.

> **Does the export still need to work offline?** The local reader keeps a complete scan available when the catalog service is down.

You can confirm several answers together, correct an assumption, explore one exception or say “continue with what we know.” Unresolved choices stay conditional. Returning reviews reuse confirmed decisions. Focused code and design reviews and verification of an agreed plan skip the general interview. For a single response, add “No questions. State your assumptions.”

You can also start with one workflow you know well. For example, a team has added retries in a network client and again in the calling application. Each layer looks reasonable on its own. Together, they might make nine requests against a three-request budget.

> Review our refresh workflow from the user action through the provider call. Check which retry guarantees we actually need. Rank the smallest worthwhile changes and tell me how to verify them. Keep this read-only.

The coordinator can clarify requirements, trace the design, plan remediation, implement authorized changes, and verify the outcome. It skips stages you've already settled. It should explain what to preserve, which decisions need your input, and how to check whether a change helped.

During implementation, the coordinator looks for work each change makes obsolete. It then reviews the combined changes against the original baseline. Code Review checks when prior results remain valid, what happens to saved state on failure and whether tests catch plausible errors even when totals still match.

## When to compare alternatives

The coordinator normally checks the expected result and a relevant boundary. A sign with a new title needs a check of the new wording and the line that should stay unchanged. That can settle the review.

When interacting fixes, uncertain benefits or weak tests could change a consequential decision, the coordinator can use [adversarial evaluation](plugin/skills/project-realignment/references/adversarial.md) automatically. For example, if two optimizations together halve report time, it can compare each addition under the same workload to see whether both justify their upkeep. One counterexample may be enough. You can also ask for this workflow explicitly.

```text
$project-realignment:project-realignment
Check whether our export changes actually helped. Compare the baseline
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

**Resuming a plan?** Select the coordinator explicitly. In [activation testing](evaluations/reports/v0.3.1.md), Codex sometimes treated a request to resume remediation as a direct coding task. Give it the plan and the precise boundary for edits.

```text
$project-realignment:project-realignment
Implement only step 1 of PLAN.md. Preserve the public API, run the regression
tests, and verify the expected improvement. Leave other steps untouched.
```

## Update or remove

For a 0.x installation, follow the [migration steps](#moving-from-0x) first. For later updates, run these commands from your original checkout. Codex installs a separate copy, so repeat the install step after pulling changes.

```sh
git pull --ff-only
codex plugin add project-realignment@project-realignment-local
codex plugin list --marketplace project-realignment-local --json
```

To uninstall the plugin, run `codex plugin remove project-realignment@project-realignment-local`. If this is the only plugin you use from this marketplace, you can also run `codex plugin marketplace remove project-realignment-local`. Your checkout stays intact.

## Contribute

See the [engineering principles and style guide](CONTRIBUTING.md) and [validation instructions](evaluations/README.md). Reports of incorrect skill selection, unnecessary rewrites, and missed constraints are especially helpful. Share a small anonymized example and the outcome you expected.

## License

Copyright © 2026 RareLight. Licensed under the [GNU Affero General Public License, version 3 only](LICENSE) (`AGPL-3.0-only`).
