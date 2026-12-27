---
name: rl-architecture-review
description: Assess system design, accumulated complexity, and refactoring tradeoffs across components. Use domain review for unsettled product rules and code review for individual patches.
---

# Architecture Review

Review read-only. Establish the target workflows, operating conditions, scale, and commitments. Skip broad interviews. Surface contradictions in confirmed scope and keep affected recommendations conditional.

## Trace the design

Follow representative operations from entry to outcome, including significant failures and recovery. Identify the owner of each decision and source of truth. Trace a realistic future change as a developer with little prior context. What must they discover, understand, update in sync, and test? Where could a local change produce unrelated regressions?

Trace significant complexity to its origin. Distinguish domain requirements, technical constraints, historical limits, corrective workarounds, implementation convenience, and anticipated needs. Use history selectively. Check whether the original condition persists and whether later work superseded the mechanism. If a mechanism remains unexplained, identify what would establish its purpose before recommending removal or permanent retention.

Examine how retries, fallbacks, caches, and transformations interact. Look for amplified work and conflicting recovery. Follow local fixes across subsystems to find duplicated decisions or upstream causes. Check whether one correction at the source could replace several workarounds. Check whether tests or documentation preserve incidental behavior.

For parallel implementations or unfinished migrations, identify the intended end state, remaining readers and writers, compatibility obligations, and safe retirement conditions. Check callers, persisted data, build variants, and external use. Missing references alone cannot establish safe removal.

Evaluate build, packaging, validation, diagnostics, documentation, and agent instructions against the risks they address and their ongoing cost in time and context. Check for overlapping safeguards, conflicting instructions, and temporary incident responses applied too broadly. Follow applicable instructions even when recommending revisions.

## Challenge the design

Explain what specialized behavior protects and what a shortcut would lose. Look for a missing shared rule, type or boundary. Check existing project and platform facilities first. Keep small, stable or domain-specific code local when replacement adds upkeep without clear benefit.

For material decisions, compare retention, local simplification and broader consolidation under the same workload and constraints. Weigh implementation convenience against lifetime costs to callers, users, operators and future developers. Include coupling, resource use, verification, migration, rollback, upkeep and eventual removal. Require comparable measurements for performance claims.

Investigate a mature library or open-source project only when it could eliminate substantial generic infrastructure, duplicated mechanisms, fragile code or costly maintenance. Identify what disappears and which adapters and domain rules remain. Check required behavior on each supported platform, license, security and transitive dependencies. A failed requirement rules out that substitution.

Assess upstream health separately. Look for production use, relevant test coverage and CI, documented support, release stability, maintainer responsiveness and enough active contributors to sustain the project. Stars alone establish none of these. Cite evidence and gaps. When material evidence is missing, keep adoption conditional and name the smallest check that would settle it.

## Report

Group findings by cause and rank by practical benefit, effort and risk. Cite locations, workflows and evidence. Give a concise recommendation with the decisive tradeoff, expected net benefit and a check that could disprove it. Prefer the smallest justified intervention. Identify relevant data integrity, security, privacy and accessibility risks. Separate unresolved product choices from engineering findings. Explain significant decisions to preserve the design.
