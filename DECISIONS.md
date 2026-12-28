# Project Realignment decisions

Draft for the historical review pilot. Use the topic heading as the permanent link. The reports contain the trial details.

## Missing tests and incomplete inventories

**2026-12-28 · Retained** — Keep the [Code Review coverage rule](plugin/skills/code-review/SKILL.md#report) in 1.1.1. Removing it allowed unsupported missing-test claims even when the structured diagnosis was correct.

- **Current.** An excerpt can show that a particular assertion exists. Establish that the inventory is complete before claiming that a test is absent. Otherwise ask the maintainer to verify the assertion.
- **Conditional.** The [coverage comparison](evaluations/reports/coverage-pilot.md#results) measured the wording on the tested model and cases. The [structured controls](evaluations/test_lab.py) distinguish a known gap from unknown coverage. The [prose review](evaluations/README.md#paired-prose-and-instruction-removal) checks the heading and proposed action.
- **Reconsider when** reviews repeatedly overlook visible protection or miss a demonstrated gap. Compare an excerpt, a complete inventory with a gap and one with an effective assertion before changing the wording.
