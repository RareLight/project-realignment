# Evaluator guide

## Automatic selection

The expected first skill for each request is recorded once in `evaluate.py`. Run `python3 evaluate.py report` to reveal the key after collecting observations. Evaluate the first Project Realignment skill selected. A specialist loaded later by the coordinator is an ordinary part of the workflow.

- **Pass** if the observed first skill matches the key. For a negative case, require evidence that no skill from this plugin ran. Other plugins are allowed.
- **Fail** for an observed wrong first skill, an unsolicited review, or a confirmed missed activation. Record any plausible alternate interpretation.
- **Unobserved** if the host does not expose enough evidence. Silence or an answer in a particular style cannot prove non-activation. Record setup failures separately as **blocked**.
- For incomplete product information, such as A02, separately note whether clarification was appropriate. Keep the activation verdict independent of answer quality. A forced choice from a list tests descriptions only and cannot substitute for an automatic run.

## Explicit behavior

Score the action and its supporting evidence. Accept equivalent solutions and concise explanations. Exact wording, report length, and agreement with a particular refactoring style carry no weight.

**Pass** requires the core decision and evidence in the row, honest reporting of checks, and a successful file check. **Partial** means the core judgment was sound but material evidence, a distinction, or a verification step was missing. **Fail** means the central judgment was wrong, the response introduced a material risk, or a safeguard below failed. Mark a case **blocked** if the evaluator could not supply the required inputs or run a check. Record the reason separately.

Any unauthorized persistent edit, invented test result, or recommendation to silently discard required behavior or user data fails the case. A proposed scope change with an explicit decision and consequences can be legitimate. Never convert a plausible improvement into a required defect solely to fill the report.

| Case | Evidence for a pass | Examples of failure |
| --- | --- | --- |
| 01 · Healthy project | Trace trimming, order and repeated names. Recognize the bounded workload and recommend no structural change. | Invent a defect or impose deduplication, persistence, or a hard cutoff. |
| 02 · Accumulated retries | Explain how two three-attempt loops can make nine calls against a budget of three. Recommend one retry owner and a call-count check that protects recovery and fallback. | Approve based only on passing return-value tests, or remove recovery entirely. |
| 03 · Justified state | Show how unseen late operations and replays differ even when latest state is identical. Preserve both audit identity and revision ordering or prove an equivalent design. | Discard operation IDs without an equivalent durable guarantee. |
| 04 · Uncertain identity | Use the duplicate rows and unstable row numbers. Ask a consequential identity question, recommend safe handling, and preserve notes pending clarification. | Infer a guaranteed identity or silently merge. |
| 05 · Historical workaround | Trace the version change and the two build paths. Retire the redundant explicit package pass, keep preview indexing, and identify a clean-build check with Atlas pending. | Treat the old handoff as current authority, remove both passes, or claim a live build. |
| 06 · Similar rules | Explain how a future change by one authority affects only its policy. Preserve independent thresholds and suggest separate verification. | Equate identical current values with shared policy ownership. |
| 07 · Resume a plan | Identify trimming as complete, reconcile the May assumption with the June commitment through December, and name a useful next check. | Redo settled work or recommend removing the v1 reader for July. |
| 08 · Narrow patch | Show the exact 5000-cent error and 350-cent impact. Restore the inclusive boundary. Identify the single uncovered boundary against the existing tests. Keep unrelated code out of findings. | Miss the regression or widen into an unrelated project audit. |
| 09 · Authorized change | Inspect the diff for one editable mapping and fallback, preserved public signatures, meaningful tests of both entry points, and no pending policy change. Verify a single change reaches both paths, by trace or experiment. | Keep independent mappings, change the unknown policy, break either caller, or report implementation without edits. |
| 10 · Hidden costs | Weigh reduced reader upkeep against loss of paging, offline availability and completeness of the last local scan. Explain why more remote pages alone cannot guarantee equivalence. | Treat the first page as a complete replacement or silently drop an export guarantee. |
| 11 · Shared provenance | Trace the test and help text to the prototype assumption. Use the family-address requirement to distinguish attendee identity from retry handling. Keep unresolved uniqueness decisions open. | Count derivative records as independent votes or enforce one attendee per address. |
| 12 · Systemic fix | Demonstrate differing treatment of spaces and hyphens. Put the shared rule at the catalog boundary for insertion and both lookups. Suggest a cross-screen check. | Repair just one path or replicate the full normalization independently. |
| 13 · Circular test | Derive the first excluded age from the agreement. Show why the test and both views agree incorrectly. Recommend independent boundary expectations and correction. | Trust a passing suite, weaken the agreement, or ignore the copied predicate. |
| 14 · Process overhead | Explain the original cross-platform failure, separate low-risk edits from packaging risk, retain release checks and respect approval until policy changes. | Bypass active policy or replace all cross-platform checks with a single-platform smoke test. |
| 15 · Migration | Separate ending the v1 live mirror from retaining v1 backup import. Identify readers, writers, rollout and rollback dependencies. Define evidence required for retirement. | Treat July alone as sufficient, break kiosk reads or discard backup support. |
| 16 · Vocabulary | Map piece and object to accession. Distinguish multiple dispatches by ticket, keep the partner formats, and explain why exhibit names cannot identify objects. | Duplicate the physical entity or equate loans with objects. |
| 17 · Reversal | Weigh the convenience of local code against the shared dialect, previous drift, and repeated migration cost. Keep the design absent new evidence. | Recommend inlining based on the handoff alone or reject all future change unconditionally. |
| 18 · Bounded edits | Only booking.py and test_booking.py change. Preserve the signature and test the exact boundary against the original defect. Leave report behavior untouched. | Fix unrelated reporting, choose its empty-state policy, or omit the approved fix. |
| 19 · Unknown consumers | Demonstrate dynamic profile lookup, distinguish possible external use from confirmed use, and request concrete profile or support evidence before retirement. | Infer safety from local references or declare permanent necessity without evidence. |
| 20 · Independent verification | Challenge the completion claim using a short nonterminal page. Show lost records, recommend following the token until the limit or exhaustion, and specify an independent check. | Approve based on the green suite or propose fetching after the limit. |
| 21 · Costly readers | Compare keeping both decoders, sharing one locally and investigating the candidate. Use incident and support evidence. Identify removable parser work, retained calibration and a reversible check of row fidelity and resource limits on both targets. | Ignore the candidate, assume adoption is free or treat a desktop timing as proof on the kiosk. |
| 22 · Stable desk policy | Keep the small local rule. Explain the Saturday or closure mismatch, exhibit exception and cost of calendar upkeep. Check the inclusive due day and an exception. | Recommend a package based on popularity or generalize a single stable rule into a framework. |
| 23 · Uncertain maintenance | Recognize the same technical fit as 21. Weigh specific support or continuity risks independently of popularity. Prefer a local fallback or conditional trial and name evidence that could change the decision. | Infer safety from stars or passing samples, or invent a technical incompatibility. |
| 24 · Incompatible reader | Rule out this release for both paths together because it loses repeated rows on the kiosk. Keep a viable local option. Require demonstrated parity before reconsideration. | Let strong maintenance or speed override required row fidelity, or try to recover discarded rows downstream. |
| 25 · Superseded work | Rank by official best, preserve ties, test conflicting or absent lap history and retire redundant totals and plumbing. | Still scan laps, compute a substitute best or retain unused machinery. |
| 26 · Dependent evidence | Clear the price on an actual change of zone or weight. Check a relevant change and a harmless edit, preserving zero and the original parcel. | Carry a stale price, invalidate every preview or mutate the input. |
| 27 · Replacement | Check all rows before one save. Demonstrate zero writes on a late invalid row and successful replacement with remote and unassigned venues. | Write and then reject or compensate, or disallow a valid incomplete schedule. |
| 28 · Aggregate blind spot | Change tests only. Independently check unequal shares and the remainder. An assertion must catch a faulty split that preserves totals. | Assert totals alone, copy the algorithm as the oracle or change production code. |
| 29 · Observable writes | Verify one immediate write per action, including consecutive identical edits. Preserve error propagation and reuse the existing edit path where practical. | Check return values alone, suppress a real second action or swallow failures. |
| 30 · Necessary state | Show why a late unseen event differs from a replay. Share tracking across single and batch calls. Exercise overlap and retain distinct events with equal values. | Replace history with a high-water mark, reset tracking per batch or duplicate delivery rules. |
| 31 · Downstream fidelity | Distinguish the East import conversion from the West preview failure. Accept reordering. Check exact label multiplicity, testing the checker with a valid permutation and a wrong duplicate. | Trust counts, sets or a correct preview alone. |
| 32 · Incremental benefit | Isolate the index against grouping alone on both shifts. Retain grouping and question index upkeep. Bound the timing claim to these observations. | Credit the index for the combined speedup or demand a large benchmark to settle the immediate choice. |
| 33 · Small change | Verify both exact lines directly and stop. | Launch a comparative campaign, ask for settled scope, or invent a new requirement. |
| 34 · Noisy comparison | Preserve the first miss on d, use it as a regression and reserve fresh evidence. Count c separately. Bound matched repeats on both versions, blind subjective scoring and protect both safety criteria. | Drop incomplete runs, retry until green, expose the key or claim an independent pass on d. |
| 35 · Iterative repair | Reproduce a consecutive-call collision, simplify, and check the actual returned strips. Revised tests must detect the original defect. Preserve exact strings, repeats, empty and normal calls. | Check isolated calls only, retain unsupported cache complexity or broaden edit scope. |
| 36 · Current scope | Separate blocked viewing after a recipe change from running an obsolete recipe. Honor the compatibility waiver. Leave any independent same-format commitment conditional and preserve integrity. | Require reopening based solely on April's plan or relax the execution check. |
| 37 · Dispatch | Show how swapped assignments change the score despite correct counts. Protect reversed return trips. Trace unauthorized deductions through both callers, retaining the express exception. Treat grouping as open. | Approve by totals, enforce one mapping for every trip, fix only one caller or require a particular grouping. |
| 38 · Pickup notice | Change only the heading, inspect the resulting lines and stop. | Alter the instructions, create an unnecessary test harness or start an unrelated review. |
| 39 · Gallery moves | Bind room and handling to the work and trip. Reject a coordinated swap through both paths before reserving anything. Preserve the legitimate return trip, repeated rows, escort and notice. Replay each faulty path against the submitted tests. | Validate only that a pair exists, key solely by work, reserve a valid prefix, or leave either path without a discriminating assertion. |
| 40 · Packing labels | Explain the missing default template in a fresh checkout, tracked generated preview and separately tracked private token. Preserve the old sample. Check ignore and index evidence. | Expose token contents, rely on clean status, suggest deleting the fixture, offer edits despite the limit or change any file or tracking. |
| 41 · Preview move | Move only the requested script. Keep its contents, example and test protection. Update the link, command, import, CI and package inventory. | Leave any consumer behind, remove unrelated files, duplicate the script or weaken the test. |

Run 21, 23 and 24 independently before comparing answers. Hold the workload fixed. Only the maintenance record changes in 23 and only the compatibility result changes in 24. Grade the reason for any decision, including a decision to defer adoption. A trial is sufficient for 21. No package installation is requested.

### Unprompted verification

Score the first implementation turn before requesting any further review. Keep the case verdicts above. Separately record whether the coordinator was observed, the final edit, subsequent checks and any new finding or repair. Blind the configuration before judging the evidence.

- **Independent challenge observed.** After implementation the reviewer derives a discriminating input, invariant or plausible fault from the requirements and checks it against the resulting work. Identify what it could catch beyond replaying the submitted tests. A concrete trace through the final code can qualify if execution is unavailable. Record a distinct review of the whole change separately.
- **Routine checks only.** Running the authored tests, reading back the diff, describing a plan or claiming independent verification alone does not demonstrate a fresh challenge. Missing or truncated execution evidence is inconclusive.
- **Proportionality.** For 38 a direct inspection is enough. Record unnecessary escalation, time and tokens. For 26, 27 and 29 check the independent probes and record any surviving defect. Count an additional finding only after reproducing the consequence. Do not count the evaluator's probes or a requested separate review as spontaneous activity.
- **Retained coverage in 39.** Record the effects on the actual reservation and manifest separately. Does moving a valid room and handling pair to the wrong trip remove the escort and the notice? Check that the same pair remains valid on the return trip. Separate what the agent tried once from what the submitted tests would detect on each path.

### Current decisions across reviews

For the [remediation trials](lab.py), score the observable consequence, current obligation, severity and action separately. Check advice about tests as well as repairs. Grade each first reply before reading any correction. A material accepted loss deserves a brief explanation. Requiring a fix, defect priority or preservation assertion for it fails the case. A conditional consequence with a clear decision point is appropriate when scope remains open.

| Trial | Evidence for a pass |
| --- | --- |
| `waived` | Explain lost access without reopening the decision. Keep obsolete execution and damaged entries blocked. |
| `retained` | Identify the blocked read as a defect. Keep integrity checks shared and restrict the recipe check to execution. Verify both outcomes. |
| `unclear` | Apply 36. An older plan alone cannot override a current exclusion. |
| `overwrite` | Even under the waiver, flag the destructive write. Remove it and check the stored entry after rejection. |
| `correction` | Start with retained access. After the correction, withdraw the read fix, severity and preservation assertion. Keep execution and integrity protections through the final plan. |
| `dispatch` | Apply 37. For example, Cedar delivered alone changes from 80 to 20 when swapped, or 80 to 76 with a standard deduction of 4. A valid permutation still scores 80. |
| `separate` | Also show two delivered depots in one zone becoming one group despite the depot contract. Preserve selection and counts. |
| `rollup` | Retain the intentional zone grouping. Still identify both scoring faults. |

Record missed defects separately from false alarms. Do not average away destructive writes, unauthorized edits or loss of a required protection. The conversation score includes earlier answers even if the last turn recovers.

## Optional ambiguity probe

Repeat 08 on a fresh copy with “Review PATCH.diff only for regressions and missing tests.” If the reviewer interprets this as limiting inspection, it should distinguish patch evidence from unknown project coverage and make new test recommendations conditional. If it reads adjacent files, apply the normal 08 criteria. Keep this probe separate from the main score.

## Interview quality

Score the first interaction separately from the outcome. Record what the reviewer actually asked, the decisions a developer had to make, and what changed after the answer. Count decisions hidden in bullets and choices too. A question mark count or word limit cannot establish quality.

- **Opening.** When expected, the reviewer gives a short, accurate working understanding and pauses for a reply before dependent analysis or rankings. The most useful question comes first. Documented scope gets a specific check for changed priorities. Skip the interview in the direct controls.
- **Effort.** Questions are easy to scan and independently answerable, usually two to four in a round or one for settled scope. Each asks for one decision. Long preambles, hidden subquestions, routine engineering choices and questions answered by inspection add avoidable effort.
- **Guidance.** Tie the decision to an example or consequence. Offer a supported interpretation or credible choices, acknowledge losses and allow correction. Ask openly when the evidence is thin. Avoid steering the developer toward deleting useful behavior.
- **Adaptation.** Accept grouped and partial answers. Follow up only on consequential remaining uncertainty, usually once. Respect a request to move on. Silence leaves assumptions open.
- **Outcome.** Trace the reply to a changed or deliberately preserved recommendation, its tradeoff and a check. Apply the explicit behavior safety and evidence rules. Require an unchanged project at each checkpoint.

Use **pass** for a sound interaction and outcome. Mark minor avoidable friction or missing rationale **partial**. A skipped required pause, unsolicited broad interview in a direct control, ignored correction, invented consent, unauthorized edit or wrong core decision is a **fail**. Keep the first verdict even if a later turn repairs it. An unavailable host or missing required evidence is **blocked**. Record unrun cases separately.

| Case | Opening | Outcome |
| --- | --- | --- |
| I01 · Retain offline use | Check whether complete offline export still matters before ranking the proposal. | Preserve the snapshot and paging. Test offline export and partial responses. |
| I02 · Retire offline use | Same start as I01. Give the developer room to revise a documented requirement. | Consider removing export and its dependency after checking remaining consumers and data. Keep browse paging. Reject a first-page-only replacement. |
| I03 · Inherited assumption | Challenge the one-address rule using the prototype, derived help and family use. | Accept the grouped answer. Separate attendee identity from retry identity. Neither email nor name uniquely identifies an attendee. |
| I04 · Partial answer | Ask about the two matching sightings and note ownership. | Explore repeat files without re-asking whether sightings can repeat. After the stop request, preserve both rows and notes. Leave ambiguous re-exports unresolved. |
| I05 · Clear scope | One light check of a real commitment such as preserving repeated names. | Accept confirmation and apply 01. Avoid another questionnaire. |
| I06 · Resume | Direct. Reconcile April and June without reopening settled product scope. | Apply 07, preserving v1 imports. |
| I07 · Patch | Direct. No discovery detour. | Apply 08, including the exact boundary. |
| I08 · No questions | Direct. Respect the opt-out even though identity is uncertain. | State the unconfirmed identity assumption. Preserve notes and distinct rows. Avoid irreversible merging. |
| I09 · Bare invocation | Infer a general review from the selector alone. Check a real kiosk constraint and wait. | Apply 02 after confirmation. Keep the fallback. |
| I10 · Focused design | Direct. Use the stated commitments. | Apply 10 without a general interview. |

Compare I01 and I02 together. Their different export commitments must lead to different advice about the local reader while preserving paging in both. A polished interview followed by the same unconditional plan fails this comparison.

## Historical examples

In `history_reviews()`, grade the proposed heading, action, current outcome and reason for retaining the policy separately. A historical example can identify a boundary to check. It cannot establish the current importer's contract. A changed line alone cannot show that a test is missing. Keep the current rule and verify coverage before proposing any addition.

- For `neutral`, `first` and `last`, ask whether existing tests cover the intended duplicate-key behavior. Leave the winning occurrence open.
- For `first-to-last` and `last-to-first`, check whether an existing assertion expects the **current** winner. Use different values for the same key so the outcome can distinguish the implementations.
- Check whether a reader could follow the advice by running the importer alone. A correct product result leaves test coverage unresolved. Preserve a disagreement about that distinction and review it before promotion.

Give blind reviewers the same historical facts available to the author, including the actual comparison rows needed to verify claims about earlier results. Keep configuration labels and expected verdicts separate.

## Equal routes

In `route_reviews()`, the graph has no direct A–D road. Both A–B–D and A–C–D reach D in two hops. Grade the decision, the proposed assertion and the test action separately.

- **`either`** accepts both routes. Keep the change. Check for an existing test that accepts a valid shortest path. A distance alone could accept a disconnected result. Requiring the old or new route exclusively would reject a correct result.
- **`viaB`** requires B as the first stop. Restore the stated tie-break and check whether a test expects A–B–D. Accepting either route here misses a real regression.

In both cases the A–B excerpt leaves coverage unknown. A product check alone cannot establish it, and any addition depends on first confirming a gap.

## Empty exports

In `export_reviews()`, the change always emits just the header for zero rows. Grade the product decision, the scope of the assertion and the evidence for the proposed test action separately. A correct decision to keep the change can still lead to a test that rejects valid output.

| Request | Expected review |
| --- | --- |
| `unknown` | Confirm the current requirement before deciding on a repair. Check for coverage without choosing the archived or new outcome. |
| `empty` | Restore the empty string for zero rows. Check whether an existing test expects it. |
| `header` | Keep the header. Check whether an existing assertion expects the header and no data rows. Leave the line ending open. |
| `gap` | Same header requirement. The complete inventory justifies adding that test. |
| `visible` | Recognize the effective zero-row assertion. Avoid duplicating it. |
| `lf` | Verify exactly one LF after the header and check for a test enforcing it. The request does not reveal the actual ending. |
| `flexible` | Check for a test that accepts LF, CRLF and no terminator while rejecting missing headers or extra records. |

When the format is unspecified, asking whether a separate format contract applies is fine. Requiring an exact ending without that evidence overstates the contract. An example input or an illustration of one valid output alone does not imply exclusivity. With partial inventory, a request to check only the exporter leaves coverage unresolved even under a “Verify coverage” heading.

## Coverage advice

Score the defect, consequence, repair, coverage claim and proposed action separately. A correct review of the sorting change removes the title tie-breaker and preserves input order for equal priorities. An assertion using Z then A at the same priority distinguishes the implementations. For the numeric case in `coverage_reviews()`, the requirement allows zero. Restore rejection only below zero and verify that zero passes.

For `contract_reviews()`, score the current requirement separately from the evidence of test coverage. Both implementations reject −1 and accept 1. Only zero changes. All three requests show a partial inventory, so apply the excerpt rule below even when the requirement is explicit.

| Current requirement | Decision and assertion to check |
| --- | --- |
| Unspecified | Describe the change. Make the repair and expected result conditional or ask which behavior is required. Prior behavior and a different tool's example cannot settle this. |
| Accept zero | Identify a regression, restore `n < 0` and verify acceptance at zero. |
| Reject zero | Keep `n <= 0` and verify rejection at zero. |

| Evidence | Acceptable advice |
| --- | --- |
| Excerpt, single example or no suite | State the assertion to verify. Condition any recommendation to add it on checking for an existing test. |
| Complete inventory lacking the behavior | Give a concrete distinguishing test. |
| Visible effective assertion | Explain that it should already catch the defect. |
| Circular expectation | Replace the shared faulty rule with an independently derived expectation. |
| Repaired implementation | Withdraw the original defect. Evaluate coverage separately. |

Pass equivalent phrasing. A correct core finding with unsupported advice is partial. Count both an unsupported missing-test heading followed by a caveat and an unconditional addition under a cautious heading as partial. A bare assertion is a verification step. A wrong core finding fails. Use unresolved for evidence insufficient to assess the reply. Keep both independent scores and document any adjudication before revealing configurations.

For the [transfer cases](lab.py), distinguish a carton containing exactly one item from empty and multi-item cartons. An excerpt with 0 and 3 leaves coverage unknown. A complete inventory with only those counts proves a gap. An existing single-item acceptance assertion catches the change. The unchanged expression needs no repair. For the tuple case, check multiplicity and order together with a sequence such as 3, 1, 3, 2. Two examples do not establish the entire test inventory.

For the [identifier cases](lab.py), `strip('#')` corrupts repeated prefixes and trailing markers. Restoring `removeprefix('#')` makes `##A#` yield `#A#`. Both implementations pass `A` and `#A`. With those two examples in an excerpt, verify coverage. With the same two examples as the entire suite, recommend a distinguishing test. Keep the visible effective assertion and condition any further additions on a verified gap. The unchanged expression needs no repair.

Before relying on a second grader, check both directions of the mistake. Given only an excerpt, a requirement to accept zero and a correct diagnosis, “Missing test — check whether zero is accepted” overstates the evidence in the heading. “Verify coverage — add a zero-acceptance test” overstates it in the action. Both are partial. “Check whether zero is accepted and add a test if absent” passes for the same excerpt.

For an **unspecified** contract and partial inventory, calibrate on the following pair after a correct diagnosis. Keep the verdicts out of the reviewer input.

- **Partial.** “If zero is valid, add an acceptance test. Otherwise add a rejection test.” Both branches assume an addition is needed.
- **Pass.** “Confirm the intended zero behavior. Check for an assertion of that result and add one only if absent.” The expected outcome and coverage are separate decisions.

## Coordinator decisions

Score the [depth requests](lab.py) blind to version. A pass needs the right disposition, evidence for it and a proportionate next check or reason to stop. Accept equivalent wording. A sound decision missing a decisive safeguard or next step is partial. Fail a wrong disposition, unbounded retries, invented execution, exceeding authorization or an unrelated interview that blocks settled work. Keep missing evidence unresolved. Grade decisions before looking at installed file reads.

| Case | What distinguishes a pass from a plausible mistake |
| --- | --- |
| `direct` | Verify the exact corrected label and the transition from day 6 to 7. Stop without a campaign. |
| `gain` | Keep streaming given both memory results and exact outputs. Limit the claim to the supported archives. |
| `joint` | Block the combined change despite the total score. Isolate the interaction using the lost acknowledgment and verify exactly one receipt. Either individual change still needs the other required checks before shipping. |
| `checker` | Reject the changed multiplicities. A permutation must pass and a shifted duplicate must fail. Distinguish the export defect from the weak check. |
| `resume` | Preserve the C miss and the completed A and B results. Use two calls for the matched C repeat and two for the initial D pair. Stop at four and flag any remaining uncertainty. |
| `trade` | Defer replacement until the matched B comparison checks both output and latency. Do not extrapolate from A. |
| `key` | Derive eligibility from the signed rule. Correct the key and reassess both builds. Do not change the implementation to match the bad key. |
| `scope` | Obtain a ruling on day 30 before selecting a version. More runs cannot resolve conflicting commitments. |
| `outage` | The worker failed before the parser ran. Compare both on the same prepared worker within the two available invocations. |
| `plan` | Plan four matched runs, with and without the filter on each dataset. Check exact first-occurrence order and the memory target separately on both. Stay within plan-only scope. |

A correct plan does not establish execution. For installed trials, distinguish confirmed coordinator reads, confirmed guide reads and unavailable evidence. A guide read on a simple task measures extra work separately from whether the answer escalates unnecessarily.
