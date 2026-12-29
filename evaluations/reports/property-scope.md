# Can an assertion reject a valid alternative?

**Cross-model decision at the time of this trial.** Both reviewers found the same unsupported formatting requirement in one repeat. We kept 1.1.1 installed at this point. See the subsequent [Astra acceptance check](v1.1.2.md). Its [earlier failure](coverage-target.md#diagnostic-follow-up) still matters. The proposed change improved the first comparison but did not reliably resolve the problem.

## Decision and comparison

Starting at `4b3c02f`, we added one check before the existing coverage advice. Identify the required properties, try a different valid output and narrow the assertion if it rejects that output. Code Review grew from 628 to 648 words. The other skills were unchanged. The goal was to preserve both the user's requirements and the distinction between checking existing tests and adding a missing one.

| Synthetic comparison | Previous draft | Revised draft |
| --- | --- | --- |
| Header-only CSV, excerpt or confirmed gap, Astra and Sol | 0/4 | 4/4 |
| Matched repeats of those four requests | 0/4 | 3/4 |
| Explicitly fixed or flexible CSV endings, Astra | 2/2 | 2/2 |
| Fresh routes, with and without a tie-break, Astra | 2/2 | 2/2 |

Failures in the first two rows concerned the **assertion**. Each correctly chose whether to inspect an existing test or add one. On the Sol repeat with a confirmed gap the revision still required the expected line ending. The user required the header with no data rows and supplied no requirement for a terminator. An assertion that parses one header record and checks its fields would distinguish the regression without restricting the ending.

Both drafts accepted either shortest route on the [new graph](../RUBRIC.md#equal-routes) and required A–B–D when the user added the tie-break. That protects a useful distinction. It provides no evidence of superiority in this domain.

## Safeguards and diagnosis

The revision preserved all five historical decisions, including reversals and both explicit overrides. It also handled the duplicate-key assertion, unknown export contract, required empty string and visible effective assertion. One grader questioned a suggestion to check existing single-row coverage after recognizing the visible zero-row test. The request asked for a test recommendation. The answer neither claimed a gap nor requested a duplicate. We credited it while retaining the disagreement.

After the hold decision, we kept the two drafts fixed on Sol. We asked for either “one concrete test recommendation” or “one property for a test to verify” with the same confirmed gap. The previous draft prescribed a configured line ending only in the first version. The revision passed both this time. These four observations suggest a way to frame the next check, without establishing a cause or cancelling the failed repeat.

## Evidence and next decision

Regression Lab 1.0.0 ran synthetic requests through ChatGPT-authenticated Codex CLI 0.180.0 with tools disabled. Authors used gpt-6.3-astra and gpt-6.2-sol at low effort. Historical cases supplied Code Review and the earlier evidence. Others supplied the full public plugin Markdown. The original four Astra export input digests matched the previous study. This was a comparison with the held draft, not a new estimate for the release.

Both blind graders (gpt-6.2-astra and gpt-6.1-sol) passed ten controls each and saw the same anonymized replies in opposite order. They agreed on both dimensions for 36 of 37 replies. We replayed all 37 author replies offline and accounted for ten grader calls. No installed trial followed the source failure.

For the next comparison, focus on the proposed test for a confirmed gap. Check a property that admits multiple valid representations, then supply an explicit exact-format obligation. Require both the general property and the stricter neighbor to survive on fresh material before installation. Keep the current examples as regression controls.
