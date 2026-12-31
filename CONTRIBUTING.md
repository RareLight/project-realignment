# Contributing to Project Realignment

Did a review miss something? Send a short request, the project constraint, what Codex did and what you expected. Include the plugin version and whether you selected a skill. Remove private code, secrets, personal paths and identifying details.

## Engineering principles

- What does the user still need? Code, tests and documentation can all agree on the wrong answer.
- What would break or get harder to maintain? Compare leaving things alone, fixing the immediate problem and combining responsibilities. Include migration, compatibility and testing costs.
- What would we lose by simplifying? Investigate unfamiliar code before removing it. Look for missing structure too.
- What could prove us wrong? Define that check up front. Report what you saw, what you couldn’t verify and what still needs a decision.

Keep reviews read-only until the user authorizes edits. Agreeing on a requirement doesn’t grant that permission.

## Where changes belong

Codex installs only `plugin/`. Edit the source checkout and keep runtime links inside the package. Reinstalling replaces the cache.

- [Local registration](.agents/plugins/marketplace.json), [manifest](plugin/plugin.json) and [artwork](plugin/assets/light.svg) cover identity, version, starter prompts and icons. Match both SVGs to their 512 × 512 PNGs.
- The coordinator selects stages, handles permissions and handoffs, and writes the final report. Each specialist in `plugin/skills/<name>/` must also work independently. Keep its `SKILL.md`, references and `agents/openai.yaml` together.

## Style requirements

Describe when to use each skill. Give an example where two overlap. State the decision, evidence and stopping point. Prefer a small edit over a longer checklist. Ask one concrete question at a time with a brief tradeoff. Let the answers determine how many questions you need.

Match skill names to folders. Use lowercase, hyphenated IDs without a publisher prefix. Keep YAML and display names consistent. Use UTF-8, LF, plain Markdown, relative links and runnable examples with synthetic data.

Keep evaluation code compatible with Python 3.9+. Use four spaces, descriptive names and the standard library where practical. Run checks locally and isolate writes in temporary copies.

## Submit a change

1. Fork, clone and branch from `main`. Reproduce the problem. For prompt changes, add a case that distinguishes good judgment from a plausible mistake. Keep the answer key outside the fixture.
2. Make the smallest fix. Preserve published selectors and behavior unless you’re proposing a migration. Keep unrelated edits separate.
3. Follow the [validation guide](evaluations/README.md). Test relevant cases in fresh sessions, including the opening and responses to corrections. Keep scratch files in `evaluations/runs/` or outside the checkout.
4. Check the diff for private data and unintended fixture changes. In the pull request, explain tradeoffs, before-and-after results, prompt length changes and skipped checks. Include an anonymized example of any remaining failure.

## Prepare a release

Update the [manifest](plugin/plugin.json), README and top [changelog](CHANGELOG.md) entry together. Use a patch for compatible fixes, minor for new features and major for incompatible workflows. For a published prompt change, bump the version before validation to preserve prior counts. Documentation outside the package can keep the current version.

Run release checks in a clean checkout. Install the candidate and compare the files. Record final word counts and a reviewed evaluation report. Explain significant growth without imposing a quota. Preserve earlier reports and distinguish first results from retests.

## Automatic marketplace publication

When a higher version passes checks on `main`, GitHub Actions copies that commit’s `plugin/` directory to the marketplace and updates the version link. The marketplace publishes a GitHub Release with an installable ZIP. Pull requests and unchanged versions skip publication.

If publication fails, rerun the package workflow on `main`. It rechecks the current commit and publishes only a newer version. See [marketplace maintenance](https://github.com/RareLight/plugin-marketplace#maintenance) for ZIP retries and deploy key rotation.
