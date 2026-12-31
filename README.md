# Project Realignment

Project Realignment is a plugin for ChatGPT and Codex that helps you review a software project. What do we still need? Where have we made things unnecessarily complicated? What’s worth fixing first?

You can start with a few questions about the project or go straight to a design decision or a patch. You get recommendations in priority order and a way to check whether the changes helped. **Your files stay as they are until you ask for changes.**

[Version 1.2.0](https://github.com/RareLight/plugin-marketplace/releases/tag/project-realignment-v1.2.0) · [Download ZIP](https://github.com/RareLight/plugin-marketplace/releases/download/project-realignment-v1.2.0/project-realignment-v1.2.0.zip) · [Install](#install) · [Evaluation results](evaluations/reports/repository-hygiene.md)

## Try a review

> We’ve added quite a bit to this project since I started it. Do we still need all of it? Have a look at the code and the original plan. Let’s talk through anything that’s unclear before you recommend changes.

Or start with one specific concern.

> We added retries in the app and in the network client. How many times could one refresh actually hit the server? We agreed to a maximum of three. Review only.

For a review without a follow-up discussion, add “No questions. Tell me what you had to assume.”

## Choose a review

| What do you want to know? | Skill | Codex selector |
| --- | --- | --- |
| Where should we start? Can we pick up an existing plan? | [Project Realignment](plugin/skills/project-realignment/SKILL.md) | `$project-realignment:project-realignment` |
| Which requirements still apply? What are the exceptions? | [Domain & Scope](plugin/skills/invariant-scope-review/SKILL.md) | `$project-realignment:invariant-scope-review` |
| Would replacing this code with a library actually simplify maintenance? | [Architecture Review](plugin/skills/architecture-review/SKILL.md) | `$project-realignment:architecture-review` |
| What could this change break? Would our tests catch it? | [Code Review](plugin/skills/code-review/SKILL.md) | `$project-realignment:code-review` |

## Working from a plan

The main Project Realignment skill coordinates the review and can implement an agreed plan. Tell it how far to go.

> Implement step 1 of PLAN.md. Leave the public API alone. Run the tests and show me whether the change helped. Hold off on the other steps.

After a consequential change, the coordinator reviews the full diff and tries a fresh counterexample in the same session. For instance, an export can have the right row count even if a duplicate replaced a missing record. The review should tell you what was actually checked and what’s still uncertain.

### When to compare alternatives

> We changed the grouping and added an index at the same time. Reports are twice as fast. How much of that improvement came from the index? Is it worth keeping?

With access to your project tools, the coordinator can [compare alternatives](plugin/skills/project-realignment/references/adversarial.md) by running the same workload with and without the index, keeping the grouping change in both.

### Repository hygiene

> Would this build from a fresh checkout? Please check what we’re tracking and whether .gitignore is hiding anything we need. Recommendations only.

A general review includes a quick [repository check](plugin/skills/project-realignment/references/hygiene.md). After substantial changes, the coordinator also checks for clutter the work introduced. You can ask for recommendations, approve specific cleanup or skip it. Focused reviews stay on topic.

## Install

For ChatGPT, follow the [RareLight marketplace instructions](https://github.com/RareLight/plugin-marketplace#chatgpt-desktop). For Codex, use Git and a CLI with `codex plugin` support. The plugin needs no separate runtime. [Upgrading from 0.x?](#moving-from-0x)

### Published version

If you’ve already added the RareLight marketplace, start with the second line.

```sh
codex plugin marketplace add RareLight/plugin-marketplace
codex plugin add project-realignment@rarelight
codex plugin list --marketplace rarelight --json
```

Check that Project Realignment is enabled, then open a new chat in the project you want to review.

### Local development

To try changes from a source checkout, register it separately. Keep the checkout in place or register its new path if you move it.

```sh
git clone https://github.com/RareLight/project-realignment.git
cd project-realignment
codex plugin marketplace add "$PWD"
codex plugin add project-realignment@project-realignment-local
codex plugin list --marketplace project-realignment-local --json
```

### Moving from 0.x

Version 1.0 changed the plugin ID, local marketplace ID and all four skill IDs. The display names stayed the same.

1. Find the old ID with `codex plugin list --json`. Before upgrading, run `codex plugin remove PLUGIN@MARKETPLACE` with that ID.
2. For a local installation, find the old registration with `codex plugin marketplace list`, remove it with `codex plugin marketplace remove NAME`, pull the update and repeat the [local Codex commands](#local-development). For the shared marketplace, follow the update instructions below.
3. Replace the old selectors in saved prompts and automations with the [current ones](#choose-a-review).

## Update or remove

To update, run `codex plugin marketplace upgrade rarelight` or, in a local checkout, `git pull --ff-only`. Repeat the corresponding `codex plugin add` command and open a new chat.

To remove the plugin, run `codex plugin remove project-realignment@rarelight` or `codex plugin remove project-realignment@project-realignment-local`. You can remove the local registration with `codex plugin marketplace remove project-realignment-local`. Your checkout stays in place.

## Contribute

[Contributing](CONTRIBUTING.md) · [Testing](evaluations/README.md) · [Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md)

## License

Copyright © 2026 RareLight. [GNU AGPL v3 only](LICENSE).
