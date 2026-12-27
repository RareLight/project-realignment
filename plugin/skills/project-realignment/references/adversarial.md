# Adversarial evaluation and refinement

Choose the smallest experiment that could change the decision. One counterexample may suffice. Respect time, cost and access limits. Evaluation alone grants no implementation or release authority. Use isolated copies and synthetic or sanitized inputs. Simulate external effects. If blocked, label proposed checks and predictions.

## Before tuning

Define the claim, protected behavior, unacceptable outcomes and stopping condition. Derive expectations independently from commitments. The baseline can be wrong. Preserve starting state, pending work and first results. For repeated tuning, reserve representative unseen cases. Keep answer keys out of trials.

## Compare

Automate permitted checks with existing tools. Pair a realistic failure with a nearby valid control. Vary one condition, then combine changes likely to interact. Check equivalent inputs, downstream results and durable side effects. Try a plausible wrong output against the checker. Require the intended assertion to fail and a valid control to pass.

Use matched inputs, settings and scoring on both versions. Bound repeats for variable results and blind subjective judgments to version. Separate gains, regressions, shared passes, shared failures and inconclusive or missing runs. Count a missed required deadline as a failure.

## Refine and stop

Minimize failures. Distinguish product defects from unclear requirements, fixture errors, grader faults and environment limits. Rescore both versions after correcting a check. Preserve initial outcomes. Within edit scope, fix the cause, retain a regression and repeat affected checks and nearby controls. Test costly additions with and without them. Prefer the simpler tie while protecting required guarantees.

Stop when evidence settles the decision or further trials cannot justify their cost. Freeze and verify the actual deliverable. A reserved case used for tuning becomes a regression. Replace it before claiming independent confirmation. Report evidence by version, unresolved risks and unverified work. Surface critical failures regardless of aggregate gains.
