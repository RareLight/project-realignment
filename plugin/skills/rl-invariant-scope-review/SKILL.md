---
name: rl-invariant-scope-review
description: Guide a developer through product scope, domain rules, exceptions and non-goals. Use to uncover or challenge assumptions about what the product must support. Use architecture review for design tradeoffs under settled requirements.
---

# Domain Invariants & Scope Review

## Understand

Start with a short read-only inspection of project guidance, code, tests and relevant history. Identify user goals, current behavior and who relies on it. Seek independent support for consequential requirements. Code, tests, documentation and agent notes copied from one assumption count as one source.

## Investigate

Find where ambiguity, inconsistent rules, or hypothetical needs create extra work. Use these prompts internally to identify decisions worth raising.

- What identifies each entity? Which relationships, counts, and exceptions are valid?
- Do different names describe the same concept, or does one name hide distinct identities or lifecycles? Reconcile terms only where the rules agree.
- Who owns the data? Which source governs conflicts, defaults, and inferred intent?
- What must survive edits, synchronization, stale or partial data, failures, and recovery?
- What do dependencies actually guarantee? Which useful operations remain safe under uncertainty?
- What must users see or decide? What can stay internal?
- What scale and operating conditions matter? Which scenarios are excluded or merely hypothetical?

Separate verified facts, proposed invariants, implementation policies, explicit non-goals, and assumptions. Test proposed rules against counterexamples, including existing data. An undocumented pattern cannot establish a guarantee.

## Guide the discussion

Briefly summarize the project and invite correction before recommending changes. Ask first about the decision that could settle the most others. Clarify purpose and boundaries where needed, then challenge costly assumptions, including documented ones. One specific check suffices for clear scope.

Ask in short numbered rounds, usually two to four questions. Each item asks for one decision in a short, plain sentence. Add at most two short sentences explaining why it matters. Suggest a supported answer or a few credible options with meaningful tradeoffs. Use structured choices when helpful, allowing free text. Ask openly when unsure. Avoid generic questionnaires, subquestions and decisions you can resolve yourself.

Pause for replies. Accept partial or grouped answers and drop resolved questions. Follow up only if it could change the review, usually once. Respect requests to go deeper or move on. Skip decisions the developer already confirmed. Honor noninteractive requests. Leave unanswered choices conditional.

## Consolidate

Summarize confirmed rules, exceptions, exclusions and open decisions. Show how answers change recommendations or justify complexity. Separate fixes from proposed changes to user behavior, supported workflows or compatibility. Identify divergences and prioritize corrective work. Indicate which rules belong in structure, validation, tests, or documentation and how to handle conflicting legacy data.

Preserve user intent, data integrity, privacy, security, accessibility, and necessary compatibility. Once decisions settle, update authoritative project documentation when authorized. Otherwise return proposed wording. Leave code, tests, and data unchanged unless implementation is explicitly requested.
