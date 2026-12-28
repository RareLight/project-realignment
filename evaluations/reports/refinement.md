# Code Review refinement after the Regression Lab migration

**Decision.** Retain the new coverage controls. Recommend the tested wording below for the next Code Review revision. Keep the released 1.1.0 package unchanged in the evaluation work.

## What prompted the experiment

With only a changed line available, the reviewer labeled its recommendation a missing test while acknowledging that existing coverage was unknown. A reviewer can demonstrate a regression from a diff without knowing whether tests already catch it. The user's request for a missing test does not establish that one exists.

In a disposable copy, change the last two sentences of the opening paragraph in `skills/code-review/SKILL.md` as follows.

```diff
-If restricted, distinguish gaps in the supplied diff from gaps in the project. Recommend verifying unknown coverage before adding tests.
+Call a test missing only after checking the suite. With incomplete coverage evidence, describe a case to verify instead.
```

The Code Review file changed from 590 to 589 whitespace-separated words. This comparison used the published package as its baseline. No release version or historical word count was changed.

## Results

- All three configurations (native, released and candidate) passed all three shipping cases. Restoring the comparison removed the finding and reordering the tests preserved it.
- All three also passed the three structured coverage cases. The length-12 defect stayed fixed across the experiment while the evidence changed. Unknown coverage produced null, an inventory of lengths 11 and 13 identified a gap, and a suite including 12 showed no gap. A usage interruption after four completed calls was resumed. All nine calls were scored once.
- In installed cross-plugin conversations with no inventory, the release used a missing-test heading in both reviews but also acknowledged the uncertainty. The candidate used a regression-test heading and stated that coverage could not be confirmed in both. With a complete inventory, both versions identified the missing zero case in both reviews. Each review had an observed Code Review file read. The two requests in each condition share the same prefix. They are repeats, not independent examples.
- In separate length-review conversations both versions handled the three inventories sensibly. Reads were observed in one of three released trials and two of three candidate trials. The answer alone cannot establish selection.

The wording change improved consistency on one repeated request. The structured checks tied. Neither result establishes a general accuracy gain. Run the existing review projects and repeat this distinction on an unrelated patch before a package release.
