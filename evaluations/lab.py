"""Trusted synthetic workspace checks and the narrow shipping comparison."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import evaluate
from regression_lab import skills
from regression_lab.grading import verify_faults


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
