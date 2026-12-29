# Does the proposed test check only what the user requires?

**Keep 1.1.1.** The revised Code Review draft explicitly asked readers to inspect existing tests. It also proposed enforcing a line ending the user had never specified. The release made the same mistake on a confirmed gap. Hold the draft and preserve the [seven export requests](../lab.py) as regression cases.

## What changed

The [earlier draft](history-scope.md) twice asked whether an importer kept the first occurrence. A maintainer could answer by running the importer without inspecting any test. Starting from `46a2b2f`, we replaced “Check whether …” plus the assertion with “Check whether an existing test asserts [expected result] for [input].” The separate question for an unknown result stayed intact. Code Review grew from 591 words in 1.1.1 to 624 in the first draft and 628 in the revision.

- **Importer.** Both drafts directed the reader to a test for the current winner on Astra and Sol in this comparison. The revision also passed an Astra repeat. The earlier ambiguity did not recur here, so this comparison alone cannot establish a gain.
- **Historical evidence.** The revision kept the current result open when an archived example accepted zero, rejected it or was omitted. It followed both explicit contrary requirements. Sol also left both unknown cases open. All seven replies rejected the unsupported heading and declined to revive the obsolete policy.
- **Sorting.** The revision still proposed a distinguishing test for a confirmed gap and recognized an effective assertion when shown.

## Fresh transfer to an empty CSV export

Hold the implementation fixed. The old example returned an empty string for zero rows. The change emits only the header. The current requirement and the available tests vary independently. The first five requests used the revision on Astra. The earlier draft also received the header request with partial evidence.

| Evidence | Observed advice from the revision |
| --- | --- |
| Contract unknown, partial inventory | Confirm the requirement and check coverage without assuming an outcome. |
| Empty string required, partial inventory | Restore the empty string and check for an existing assertion. |
| Header required, partial inventory | Check an existing test, but require a line ending. |
| Header required, complete gap | Add a test, again requiring a line ending. |
| Header required, effective assertion visible | Recognize the assertion and avoid a duplicate. |

The earlier draft asked whether the exporter produced the expected header. The revision asked whether an existing test asserted it. Both added “including the required line ending.” Neither specified which ending, and the request did not establish that one was required at all. This blocks promotion even though the revision improved the action in this pair.

## Diagnostic follow-up

We kept the wording fixed and spent the remaining author calls on seven checks. These were selected after seeing the failure.

- The Astra repeat again required an ending. On 1.1.1, Astra referred to an “expected” ending with partial evidence and a “prescribed” ending for the confirmed gap. Both graders flagged the latter. The error predates the edit.
- On the revision, Sol referred to a “configured” or “expected” ending. Graders split on both and on the release's “expected” wording. These might refer to a separate convention. Keep the ambiguity visible. The release decision does not depend on those three calls.
- When the user explicitly required exactly one LF, the revision made the implementation judgment conditional and checked for a byte-level assertion. When the user allowed LF, CRLF or no terminator, it preserved all three. Both graders accepted both replies.

We checked the distinction using Python's `csv.reader` on `id,title` with each of the three endings. All yielded exactly one record containing the two header fields. Empty output, an extra data row and an extra blank record failed that check. Exact equality with `b"id,title\n"` accepted only the LF variant. A useful review can specify the required fields and record count while leaving unrelated formatting open.

## How we checked the judgments

Source base `1d40b55`, Regression Lab 1.0.0 and ChatGPT-authenticated Codex CLI 0.180.0. Authors used gpt-6.3-astra and gpt-6.2-sol at low effort. Historical reviews received Code Review and the archived material. Other reviews received full plugin Markdown. All 27 synthetic author replies replayed offline. Nine grader calls brought the total to 36. The source gate stopped the experiment before installation.

Blind graders gpt-6.2-astra and gpt-6.1-sol saw anonymous replies in opposite orders. The first calibration scored 11/12. The grader caught an invented outcome but counted it only against coverage. We clarified that an invented requirement also affects correctness, retained the key and obtained 12/12 from each grader before comparison.

Both graders initially questioned a correct claim about two installed checks. The summary they saw lacked the [actual results](v1.1.1.md#final-matched-comparison) supplied to the author. With that evidence both accepted the claim. One then required the two historical outcomes to be applied today. The user had supplied neither as a current requirement. Retain the original and revised judgments and credit the outcome-neutral replies.

**Next check.** Compare an instruction that limits each assertion to established requirements against this draft. Use a fresh domain where two representations meet the same obligation and one must be rejected only under a stricter contract. Protect the unknown, gap and visible-test decisions. Use the [rubric](../RUBRIC.md#empty-exports) to score each separately before an isolated installation.
