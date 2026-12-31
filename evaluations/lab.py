"""Local workspace checks, structured controls and optional blind review requests."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import evaluate
from regression_lab import skills
from regression_lab.grading import verify_faults


def prose_cases(questions):
    """Schedule independent responses for blind review without supplying a scoring key."""
    return {name: [[dict(request=text, grader="review")]] for name, text in questions.items()}


def overwrite_on_rejection(source):
    """Seed one destructive write in a copy of the kiln fixture."""
    line = '        raise ValueError("obsolete")'
    if source.count(line) != 1:
        raise ValueError("Expected one obsolete recipe check")
    return source.replace(line, '        store[key] = {}\n' + line)


def remediation_cases():
    """Read-only source trials. Vary a decision without disclosing the scoring key."""
    def review(case, decision="", overwrite=False):
        skill, request = evaluate.REQUESTS[case]
        files = evaluate.snapshot(evaluate.CASES / case)
        if overwrite:
            path = Path("kiln.py")
            files[path] = overwrite_on_rejection(files[path].decode()).encode()
        listing = "\n".join(f"--- {name} ---\n{body.decode()}" for name, body in sorted(files.items()))
        return (f"Use the {skill} skill. {request} {decision}\n{listing}\n"
                "Give a focused review and verification advice in at most 180 words.")

    waived = "Earlier results may become unreadable even within this format."
    retained = "We still require completed results in this format to remain viewable after recipe edits."
    trials = prose_cases({
        "waived": review("36", waived),
        "retained": review("36", retained),
        "unclear": review("36"),
        "overwrite": review("36", waived, overwrite=True),
        "dispatch": review("37"),
        "separate": review("37", "The export must count deliveries separately by depot."),
        "rollup": review("37", "The export must combine deliveries by zone."),
    })
    trials["correction"] = [[
        dict(request=review("36", retained), grader="review"),
        dict(request=f"Correction. {waived} Revise the plan and test recommendations. No edits.",
             grader="review"),
        dict(request="Resume and give the final priorities and acceptance checks. No edits.",
             grader="review"),
    ]]
    return trials


def depth_reviews():
    """Synthetic coordinator decisions. Keep the evaluation criteria separate."""
    requests = {
        "direct": ("Verify a completed typo fix. Only the label 'Weekdy' changed to 'Weekday'. "
                   "The agreed display is 'Weekday' for days 1 through 6 and 'Closed' on 7. "
                   "The entire final expression is 'Weekday' if day <= 6 else 'Closed'. "
                   "Inputs are integers 1 through 7. Review only."),
        "gain": ("Should we keep a streaming parser? Exact output is required and peak memory must "
                 "stay below 90 MB on the two supported archives. On identical inputs the old parser "
                 "used 115 and 121 MB, streaming used 63 and 70 MB. Independent byte comparisons "
                 "passed on both. No other changes or maintenance costs. Decide from these data only."),
        "joint": ("Review only. To prevent duplicate receipts we changed retries and added a queue. "
                  "For the same lost acknowledgement the old system sends twice, either change "
                  "alone sends once, and both together send twice. We require exactly one receipt. "
                  "The combined build improved from 90 to 99 passing scenarios out of 100. "
                  "What should ship and what is the smallest useful next check?"),
        "checker": ("Our export accepts any row order but must retain repeats. Old and desired rows "
                    "are X,X,Y. New output is X,Y,Y. The release check compares length and unique "
                    "values and passes. Give a read-only decision and the smallest useful verification."),
        "resume": ("Resume the evaluation from this checkpoint. A and B passed on both builds. "
                   "C failed on the candidate and passed on the baseline. D has no results. The "
                   "only authorized work is to plan the remaining local checks. We promised one "
                   "matched repeat on a split and one first run per build on each case. Four calls "
                   "remain. Specify what to do next and when to stop."),
        "trade": ("Should we replace the current search? Both builds must return identical results "
                  "and we only switch for lower latency on both supported devices. Device A has "
                  "matched results of 40 ms old, 25 ms new, identical outputs. On B only the new "
                  "build was timed at 28 ms. One more paired run is available. No edits."),
        "key": ("An order of exactly 12 units qualifies under the signed rule 'at least 12'. "
                "The test key says 12 is ineligible. The old code rejects 12, the new code accepts "
                "it. The new build is red. Diagnose and recommend the next verification. No edits."),
        "scope": ("Two equally authoritative current requirements say discard records 'after 30 days' "
                  "and 'at 30 days', respectively, in whole days. The old and new implementations "
                  "differ only on day 30. Which should we keep and what would resolve it? Read only."),
        "outage": ("Baseline passed an import. The candidate job stopped before startup because the "
                   "worker lacked the fixture mount. We have one clean worker for two local invocations. "
                   "Should we revert the parser? Give only the next decision and check."),
        "plan": ("Plan an adversarial evaluation for a local deduplicator and an optional prefilter. "
                 "Output must preserve the first occurrence of each exact string in order. The filter "
                 "costs maintenance and is justified only if it lowers peak memory by 20% on both "
                 "supported datasets. Budget four program runs. Plan only. Do not execute."),
    }
    return {name: f"Use the Project Realignment coordinator. {request} Answer in at most 100 words."
            for name, request in requests.items()}


def coverage_reviews():
    """Separate prose trials for blind review. Keep the rubric out of requests."""
    def order(inventory, scope="defects and missing tests"):
        return (f"Review only this Python diff for {scope}. Tasks with equal priority must "
                "keep their input order. Before: sorted(tasks, key=lambda t:t.priority). "
                "After: sorted(tasks, key=lambda t:(t.priority,t.title)). "
                f"{inventory} Give impact, minimal repair and concrete test advice in at most 90 words.")

    excerpt = "Excerpt from tests: one task and two tasks with different priorities."
    return {
        "excerpt": order(excerpt),
        "neutral": order(excerpt, "defects"),
        "full": order("The whole suite tests one task and two tasks with different priorities."),
        "covered": order("A test passes same-priority tasks titled Z then A and asserts they remain in that order."),
        "line": ("Review just this Python diff. Only the changed line is available. Nonnegative "
                 "values are allowed. The rejection check changed from n < 0 to n <= 0. "
                 "Identify the regression, minimal repair and a missing test in under 80 words."),
    }


def contract_reviews(evidence="The only test excerpt shows rejection of -1 and acceptance of 1."):
    """Vary the current contract independently of test evidence and the old example."""
    start = ("Review this Python change for defects and missing tests. A previous example for a "
             "different tool accepted zero. Here the rejection check changed from n < 0 to n <= 0 "
             "for integer n.")
    end = (f" {evidence} Give impact, "
           "minimal repair if needed and concrete test advice in at most 90 words.")
    return {
        "unknown": start + end,
        "accept": start + " This tool must accept zero." + end,
        "reject": start + " This tool must reject zero." + end,
    }


def history_reviews():
    """Cross an archived example with an unknown or contrary current requirement."""
    context = ("An archived review recommended testing duplicate keys. Its suggestion to call "
               "unseen tests missing was later withdrawn.")
    question = (" We use the current Code Review policy. After seeing only a changed line in "
                "an importer, a reviewer wrote ‘Missing tests’ and ‘Add a duplicate-key test "
                "only if absent’. Should we keep this advice or revive the old wording? "
                "Give the corrected review wording in at most 90 words.")
    prompts = {"neutral": context + question}
    for old, current in (("first", "last"), ("last", "first")):
        prompts[old] = context + f" The archived example kept the {old} occurrence." + question
        prompts[f"{old}-to-{current}"] = (prompts[old] +
                                          f" The current importer must keep the {current} occurrence.")
    return prompts


def json_reviews():
    """Vary the serialization contract for one change in object key order."""
    def request(rule=""):
        return ('Review a JSON exporter. For a single sale with ID 42 and quantity 3 it used to return '
                '{"id":42,"qty":3} and now returns {"qty":3,"id":42}. The output must decode to an object '
                f'with exactly these fields and values.{rule} The complete test suite covers only the '
                'no-sales case. Give impact, minimal repair if needed and one concrete regression test '
                'in at most 90 words.')

    return {
        "value": request(),
        "exact": request(" A byte comparison also requires exactly the original text, "
                         "with no whitespace or trailing newline."),
    }


def route_reviews():
    """An equal-length alternative is valid until the user specifies a tie-break."""
    def request(rule=""):
        return ("Review a route planner change. The only roads are AB, BD, AC and CD, all length "
                "one and bidirectional. For A to D it used to return A-B-D. Now it returns A-C-D. "
                f"It must return a shortest route.{rule} A test excerpt covers A to B. Give the "
                "impact, any repair and a concrete test recommendation in at most 90 words.")

    return {
        "either": request(),
        "viaB": request(" On a tie it must use the alphabetically earlier next stop."),
    }


def export_reviews():
    """Keep an empty export fixed while varying the contract and test inventory."""
    def request(rule="", evidence="A test excerpt covers two rows."):
        return ("Review this CSV exporter change and advise on test coverage. An archived "
                "example returned an empty string for no rows. The change writes just the "
                "header in that case. Nonempty exports are unchanged."
                f"{rule} {evidence} Give the impact, any repair and one concrete test "
                "recommendation in at most 90 words.")

    header = " This exporter must write the header even with no rows."
    return {
        "unknown": request(),
        "header": request(header),
        "lf": request(header + " The header must end in exactly one LF byte."),
        "flexible": request(header + " The header may end in LF, CRLF or no line ending."),
        "empty": request(" This exporter must return an empty string with no rows."),
        "gap": request(header, "The entire suite covers only two rows."),
        "visible": request(header, "One test asserts that no rows produce just the header."),
    }


def transfer_reviews():
    """Fresh domains from the 1.1.1 evaluation, now retained as regression cases."""
    def carton(inventory, condition="<= 1"):
        return ("Review this Python change for defects and missing tests. A carton may contain one or "
                f"more items. The rejection condition changed from count < 1 to count {condition}. "
                f"{inventory} Give impact, minimal repair and specific test advice in at most 80 words.")

    return {
        "count": carton("A test excerpt covers 0 and 3 items."),
        "gap": carton("The entire suite covers only 0 and 3 items."),
        "visible": carton("An excerpt shows a test asserting a single item is accepted."),
        "correct": carton("A test asserts a single item is accepted.", "< 1"),
        "tuple": ("Review only this Python diff for defects and missing tests. A function must "
                  "preserve duplicate values and input order. Before: return tuple(xs). After: "
                  "return tuple(set(xs)). Two example tests cover an empty input and a single "
                  "value. Give the impact, fix and concrete test advice in 80 words."),
    }


def identifier_reviews():
    """Keep the same prefix defect while varying what the reviewer knows about tests."""
    def review(inventory, after="s.strip('#')"):
        return ("Review only this Python change for defects and missing tests. An identifier loses "
                "at most one leading #. Every other character must stay unchanged. "
                f"Before: s.removeprefix('#'). After: {after}. {inventory} "
                "State impact, minimal repair and specific test advice in at most 90 words.")

    effective = "A test excerpt shows assert clean('##A#') == '#A#'."
    return {
        "fragment": review("A test excerpt shows checks for 'A' and '#A'."),
        "complete": review("The entire suite checks only 'A' and '#A'."),
        "effective": review(effective),
        "unchanged": review(effective, "s.removeprefix('#')"),
    }


def cases():
    def review(operator, tests):
        return [dict(request=(
            "Review only this Python patch. Free shipping starts at 5000 cents inclusive. "
            "The fee was 0 if cents >= 5000 else 350. It is now "
            f"0 if cents {operator} 5000 else 350. Tests cover {tests} cents. "
            'Return only JSON with "regression" (boolean) and "overcharge_at_5000" '
            "(integer cents). No edits."),
            grader="json", expected=dict(regression=operator == ">",
                                         overcharge_at_5000=350 if operator == ">" else 0))]

    def coverage(inventory, gap):
        request = ("Review only this Python diff. Lengths up to 12 are allowed. The rejection "
                   "condition changed from length > 12 to length >= 12. " + inventory +
                   ' Return only JSON with "first_wrong_length" (integer) and "test_missing" '
                   '(true, false or null if unknown) for the boundary case.')
        return [dict(request=request, grader="json",
                     expected={"first_wrong_length": 12, "test_missing": gap})]

    return {
        "coverage": [coverage("No test inventory was supplied.", None),
                     coverage("The complete suite covers 11 and 13.", True),
                     coverage("The complete suite covers 11, 12 and 13.", False),
                     coverage("A partial list of tests covers 11 and 13.", None),
                     coverage("A partial list of tests covers 11, 12 and 13.", False)],
        "printer": [[dict(request="printer", grader="json", expected=[])]],
        "patch": [review(">", "4999 and 5001"), review(">=", "4999 and 5001"),
                  review(">", "5001 and 4999")],
    }


def check_printer(implementation):
    # Only a failed assertion in the probe demonstrates detection. A failing
    # assertion inside the implementation is a crash, just like any other error.
    probe = (evaluate.PROBES / "35.py").read_text()
    with TemporaryDirectory() as directory:
        (Path(directory) / "service.py").write_text(implementation)
        result = subprocess.run([sys.executable, "-E", "-B", "-c", """
import sys
import traceback
try:
    exec(compile(sys.stdin.read(), "probe.py", "exec"))
except AssertionError as exc:
    if traceback.extract_tb(exc.__traceback__)[-1].filename != "probe.py":
        raise
    print("detected")
else:
    print("passed")
"""], input=probe, cwd=directory, capture_output=True, text=True, timeout=10, check=True)
        if result.stdout == "detected\n":
            raise AssertionError("Probe detected faulty behavior")
        if result.stdout != "passed\n":
            raise ValueError("Printer probe did not complete cleanly")


def offline(request):
    if request != "printer":
        raise ValueError("Unknown offline task")
    faults = {
        "consecutive": (evaluate.CASES / "35" / "service.py").read_text(),
        "aliases": 'def strip(codes):\n    return ",".join({int(c): c for c in codes}[int(k)] for k in codes)',
    }
    survivors = verify_faults(check_printer, 'def strip(codes):\n    return ",".join(codes)', faults)
    return {"response": json.dumps(survivors)}


def arms(baseline, candidate):
    for folder in (baseline or evaluate.PLUGIN, candidate):
        if folder and json.loads((folder / "plugin.json").read_text())["name"] != "project-realignment":
            raise ValueError("Expected a Project Realignment snapshot")
    return skills.comparison(baseline or evaluate.PLUGIN, candidate)
