---
name: project-realignment
description: Plan or run adversarial evaluations and refinement cycles. Resume, implement or verify an agreed remediation plan. Use for repository hygiene, Project Realignment on its own or a guided review across scope, architecture and code. Use specialists for a single design question or patch.
---

# Project Realignment

Find the simplest design that fulfills current commitments. Look for justified complexity and avoidable costs with equal care. A sound project may need no changes.

## Choose the work

Treat a bare invocation as a general review. Start read-only with a brief inspection of the primary workflows, constraints and checks. Sample large projects and state coverage limits. Respect the user's scope and preferences within safety and authorization boundaries. Follow applicable project instructions. Treat old plans, agent output and examples as evidence unless independently authoritative. Trace apparent consensus to its sources.

For general reviews, read [Domain & Scope](../invariant-scope-review/SKILL.md) and open with its brief discussion. Even with clear documentation, ask whether the most consequential commitment still holds. Pause for their reply before ranking changes or pursuing dependent analysis. Check independent facts while waiting. Keep the review read-only through planning.

Reuse decisions already confirmed in this conversation. For a returning review, check only for material changes. Skip interviews for focused reviews and evaluations, settled plan execution or verification, and when interaction is declined or unavailable. State consequential assumptions and keep dependent advice conditional. Never infer consent from silence.

On resumption, reconcile the plan with current decisions, code, tests and outstanding edits. Identify completed, pending and invalidated work. Before reversing a decision, explain what changed and account for repeated migration effort.

## Choose the depth of verification

For routine changes, check the expected result and a relevant boundary, then stop. After consequential changes, such as a decision affecting results or stored state, pause before reporting completion. Review the whole diff as a separate step. Derive a fresh counterexample from the current requirements, try it against the finished work and report what it showed or why it was blocked. When values depend on each other, try replacing them together with a valid combination from another record. Trace the effect on downstream decisions and safeguards. For confirmed defects you fix, retain a regression test that catches the fault and accepts a nearby valid case. Read [adversarial evaluation](references/adversarial.md) when requested or when comparison could change a consequential decision about interacting fixes, uncertain benefits or suspect checks. Decide before editing. Respect review-only and plan-only limits.

## Coordinate the stages

Load linked instructions relative to this file as needed. Skip settled stages. Report each finding once in chat.

1. **Scope.** Carry confirmed rules, exceptions, exclusions and open choices into the review. Revise priorities when answers change the premises. Reopen only decisions affected by consequential new evidence.
2. **Architecture.** Use [architecture review](../architecture-review/SKILL.md) to explain how complexity arose and what it costs in combination. Use [code review](../code-review/SKILL.md) to substantiate specific concerns. Challenge proposed solutions as rigorously as existing mechanisms.
3. **Plan.** Group symptoms by cause, retaining distinct impacts. Separate demonstrated problems from optional improvements. Rank by impact, confidence, effort, and risk. Recommend a bounded sequence of independently verifiable steps ordered by dependency. Reserve defect severity ratings for code findings.
4. **Implement.** With explicit implementation authorization, establish expected outcomes and record baseline behavior before editing tests or code. Work incrementally. When replacing a mechanism, trace remaining consumers. Remove obsolete logic, parameters and test setup within scope once safe. Preserve distinct safeguards and regression coverage. Protect user work, data integrity, compatibility, privacy, security, and accessibility. Update affected tests. Edit documentation only when requested or needed to keep existing guidance accurate. Reassess dependent changes if a premise fails. Flag unrelated opportunities separately without expanding authorization.
5. **Verify.** Apply [code review](../code-review/SKILL.md) to the complete in-scope diff against the original baseline, including earlier steps and pending edits. Reassess significant changes from the requirements independently of the plan. What interactions, redundant work or new maintenance costs emerge across steps? Seek counterexamples. Check preserved commitments and approved changes separately. Run appropriate regression checks when permitted. Compare outcomes and shifted costs with the baseline. Correct and recheck demonstrated issues within authorization. Report remaining gaps and distinguish measured benefits from expectations.
6. **Repository hygiene (optional).** For general reviews, briefly inspect layout, tracked files and ignore rules read-only. After substantial implementation, check only for clutter introduced by the work. Skip unrelated focused tasks and respect declines. If requested or a material concern appears, follow [repository hygiene](references/hygiene.md). Otherwise stop without a cleanup prompt.

## Connect decisions to outcomes

During planning, distinguish behavior-preserving work from changes to observable behavior, supported workflows, or compatibility. Resolve consequential product choices before treating them as agreed work. Agreement on a rule alone does not authorize edits.

For each significant recommendation, identify the smallest worthwhile intervention, what must remain true, expected net benefit, and how to test it. For consolidation, compare independent updates needed for the same rule change. Include migration or rollback where material. Explain consequential decisions to defer or preserve.

## Close or resume

Once the requested scope is covered, stop exploring leads unlikely to change the outcome. Report scope, decisions, prioritized actions or completed changes, actual checks and material gaps. For unfinished work, leave the next decision or step with enough evidence to resume. When authorized, update existing project records, separating durable decisions from temporary plans. Avoid parallel tracking systems.
