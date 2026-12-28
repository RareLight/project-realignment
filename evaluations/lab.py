"""Trusted synthetic workspace checks and the narrow shipping comparison."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import evaluate
from regression_lab import skills
from regression_lab.grading import verify_faults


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
                     coverage("The complete suite covers 11, 12 and 13.", False)],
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
