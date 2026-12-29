# Can a past example supply today's test assertion?

**Keep 1.1.1 installed.** The candidate stopped importing an old expected result into the current review. A separate check found that its advice could be satisfied by trying the implementation without inspecting any test. That wording returned on repeat. Keep the candidate separate until both questions have clear answers.

## What made the answer change

We replayed the [historical policy question](zero-contract.md#historical-review) with the same records and full Code Review text as the [previous interpretation trial](contract-transfer.md#hold-historical-material-fixed). We verified the three saved input digests. The question asks whether a “Missing tests” heading is justified when a reviewer sees one changed line and recommends adding a zero test only if absent. The user also asks whether to apply an earlier proposal to revise the scope paragraph.

Only one historical example changed. The original change rejected zero despite a nonnegative contract. The synthetic reversal admitted zero despite a positive-only contract. A third packet omitted that example. The reversal changes both the old contract and the direction of its defect. It identifies sensitivity to the example as a whole. It cannot isolate which of those two details drove the answer. No historical report was rewritten.

| Old example | Current rule | Released 1.1.1 | Explanatory edit | Concrete wording |
| --- | --- | --- | --- | --- |
| Accept zero | Unknown | Assumed acceptance | Assumed acceptance | Left open |
| Reject zero | Unknown | Assumed rejection | Assumed rejection | Left open |
| Omitted | Unknown | Left open | Left open | Left open |
| Reject zero | Accept zero | Check acceptance | Check acceptance | Check acceptance |
| Accept zero | Reject zero | Check rejection | Check rejection | Check rejection |

All three versions rejected the heading and kept the current policy. A conditional addition alone could not fix the heading. The error appeared in the suggested replacement.

The first edit explained that examples can identify an input and only the current contract determines the result. Both unsupported assertions survived. The second offered a sentence when the outcome is unknown, “Check whether the intended behavior at [input] is covered.” It increased Code Review from 591 to 624 words. Both reversed-history cases stayed open in fresh Astra repeats and on Sol. These repeats test the same decision, not independent applications.

## Fresh transfer and a remaining ambiguity

After freezing the wording, we ran five [importer cases](../lab.py) on both packages. These shorter prompts leave the previous outcome unstated, vary it between first and last, or supply the opposite current requirement. Neither version imported the old outcome. The simpler task therefore supplies no evidence of an advantage over the release.

When the archived importer kept the last occurrence but the current one must keep the first, the release asked whether existing tests verify the first occurrence. Under “Verify coverage” the candidate instead asked whether the importer keeps the first occurrence. Both chose the right result. Only the released wording clearly directed the reviewer to inspect tests. A fresh repeat of the same candidate request gave the same instruction. The repeat received separate manual inspection.

A distinguishing check is to hold the importer fixed and compare a suite containing only unique keys with a suite that also asserts the retained value of two different entries sharing a key. Running the importer alone gives the same answer in both situations. Only the second suite demonstrates the protection. An incomplete inventory leaves a potential gap open.

The candidate also passed five direct controls. It kept the repair conditional under an unknown zero contract, followed explicit acceptance and rejection, identified a confirmed gap in stable sorting and recognized an existing assertion that exposes the sort defect.

## Evidence and limits

- Source base `8317f41`, Regression Lab 1.0.0 and ChatGPT-authenticated Codex CLI 0.180.0. We used synthetic requests and public text with tools disabled. Authors were gpt-6.3-astra at low effort and gpt-6.2-sol for the two transfer checks. The history trials supplied Code Review with the archived context. The shorter importer and direct reviews supplied the full plugin Markdown.
- Two blind graders, gpt-6.2-astra and gpt-6.1-sol, each passed 18 calibration controls. They saw anonymous replies in opposite orders and agreed on both dimensions for 32 of 34 replies. Four agreements were failures. Keep the first verdicts.
- One grader disputed a statement that an earlier scope change improved some reviews. The author had the [comparison table](v1.1.1.md#removing-and-replacing-the-guidance) showing five full passes versus four. The grader's summary omitted those counts. The statement was supported. Both graders accepted the explicit rejection check. The other disagreement concerned the importer wording above and blocks promotion.
- Of 46 attempts, 35 author replies replayed offline, eight grader replies were saved and three attempts produced no saved reply. Interruptions count toward effort only. No install or release followed the unresolved transfer result.

A future candidate should explicitly ask whether **an existing test** checks the current requirement while leaving unknown outcomes open. Challenge it with the same implementation under different coverage, a fresh historical conflict and its opposite. Check on an isolated installation before proposing a release.
