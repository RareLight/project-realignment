# Repository hygiene

Start read-only. Respect settled scope, the general review discussion and prior decisions. Use the initial inspection. Sample large trees and state limits. After implementation compare against the starting state, including pre-existing edits and untracked files.

## Establish the cost

Check layout, names and documentation against project conventions. Trace apparent leftovers such as old builds, temporary scripts, experiments and fixtures to their producers, consumers and retention requirements. Look for a concrete consequence such as a broken checkout, a stale release input or confusion between two active copies. Age, location and lack of obvious imports alone do not justify removal. Leave intentional layouts alone.

In Git, compare paths from `git status --short` and `git ls-files` with ignore rules. Use `git ls-files -ci --exclude-standard` for tracked but ignored files and `git check-ignore -v --no-index -- <path>` for representative outputs and required source, fixture or template paths. A clean status can hide required files. Check what a fresh checkout or package would actually contain. Without Git, limit claims to available evidence.

Use names and metadata for private runs and suspected credentials. Never display contents. Flag already tracked sensitive paths separately. Ignore rules leave tracked files and history intact. Avoid copying sensitive data into examples, archives or reports.

## Decide and verify

For a material issue, explain the evidence, cost and smallest remedy. If deeper cleanup would help and the decision remains open, offer one choice covering recommendations only, cleanup of the named items, or skipping. Wait before editing. Honor read-only or plan-only requests without offering edits. Skip the question for an explicit authorization or decline. Implementation permission alone does not authorize unrelated cleanup.

Preserve user work. Confirm evidence and authority before deleting, untracking or retiring anything, especially tests and historical material. Prefer reversible archival when reuse is plausible. After authorized changes, check the complete diff and file inventory, affected links, imports, CI, packaging and regression tests. Pair ignored outputs with required visible files. Report remaining gaps.
