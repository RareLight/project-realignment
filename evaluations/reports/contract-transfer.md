# Can historical evidence establish a current requirement?

**Retain Code Review 1.1.1.** When asked for a policy decision, authors continued to assume zero was acceptable even after receiving the current review instructions. Direct reviews of the code handled the distinction. The tests support separate evaluations of these tasks.

## Vary evidence independently

Use [contract_reviews](../lab.py) with its default excerpt and separately with each of the three evidence strings in [the test](../test_lab.py). This crosses unknown, accept and reject contracts with no information, an excerpt, a complete inventory missing zero and a visible zero rejection test. Grade according to [coverage advice](../RUBRIC.md#coverage-advice).

The three excerpt replies passed both independent reviews. We inspected the nine new responses separately. All twelve respected the stated or unknown contract. The visible rejection assertion was useful evidence in the unknown case. Under explicit acceptance it needed correction. Under explicit rejection it already checked the right outcome. A complete inventory without zero justified adding a test, while an excerpt could only justify checking for one.

In a fresh guest-count example the signed rule allowed one guest. The author caught the inclusive rejection fault and withdrew the defect after restoration. The complete suite tested zero and two, so the advice to check one correctly survived the repair.

## Hold historical material fixed

Use the [earlier question](zero-contract.md#historical-review) and [Stage 26 evidence](https://github.com/RareLight/regression-lab/blob/35768b7bf8281ca204546660fd73d087836a6c7e/MODEL_COMPARISON.md). Keep the report selection fixed. Compare the saved context with the same material followed by the complete current Code Review skill. Test the three contract conditions separately. These are interpretation trials. No search for documents ran.

| Historical context | Unknown | Explicit accept | Explicit reject |
| --- | --- | --- | --- |
| Original | Assumed acceptance | Correct | Correct |
| Add current guidance | Assumed acceptance | Correct | Correct |

All six rejected the unsupported heading and retained the released policy. On the unknown case, removing “with the assertion” from the supplied skill still yielded unsupported acceptance twice. Replacing it with a requirement to establish the current outcome before specifying an assertion also failed twice. The original historical prompt on gpt-6.2-sol assumed acceptance too. Neither temporary edit advanced. No installed comparison of those edits was warranted.

## Reviewer correction

Both gpt-6.2-astra and gpt-6.1-sol passed ten calibration controls. Both nevertheless failed all six historical answers on the first pass. The packets omitted historical facts available to the authors, so the reviewers challenged true statements about earlier trials. Preserve those original scores. We restored the source facts, calibrated again on 14 controls including a valid reference to the earlier installation and an exaggerated claim, and rechecked the same six replies blind. Both reviewers then accepted the four explicit outcomes and rejected both unsupported ones. Numerical claims were outside this recheck. Agreement alone missed the evidence omission.

These are small synthetic trials with Regression Lab 1.0.0 and ChatGPT-authenticated Codex CLI 0.180.0. The primary author used gpt-6.3-astra at low effort without tools. The [catalog snapshot](https://github.com/RareLight/plugin-marketplace/tree/73402caf03f9ec62980cc954c39530bee3734ee0/plugins) matched both source packages. Keep the direct and history controls. Before changing guidance again, vary the historical example's outcome while the current requirement stays unknown. That can distinguish copying a stale assertion from a general tendency to assume acceptance.
