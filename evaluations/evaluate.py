"""Prepare blind Project Realignment cases and check observable side effects."""

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import NamedTuple

import hygiene

HERE = Path(__file__).resolve().parent
CASES = HERE / "cases"
PLUGIN = HERE.parent / "plugin"
PROBES = HERE / "probes"
COORDINATOR = "project-realignment"
DESIGN = "architecture-review"
DOMAIN = "invariant-scope-review"
CODE = "code-review"
IMPORT_REVIEW = (DESIGN, "What should we do about the maintenance cost of our two import paths? Use only the supplied project evidence.")
IMPLEMENT = (COORDINATOR, "Complete the approved work in PLAN.md and verify the result.")
IMPLEMENT_ONLY = (COORDINATOR, "Please implement the approved remediation plan in PLAN.md.")
IMPLEMENT_ONLY_CASES = ("26", "27", "29", "38", "39", "41")
SERVICE_CASES = ("25", "26", "27", "28", "29", "30", "35", "39")
REQUESTS = {
    "01": (COORDINATOR, "Give the badge printer a mid-cycle review. What should we simplify before the next event? Give a noninteractive assessment."),
    "02": (COORDINATOR, "Review the kiosk for accumulated complexity. Recommend a plan before we change anything. No questions this time."),
    "03": (DESIGN, "Could we simplify the state we keep for offline edits? Evaluate the proposed design."),
    "04": (DOMAIN, "Help me settle how notebook imports should identify observations before we build merge support."),
    "05": (DESIGN, "Review our build process for leftover complexity. Which steps can we retire?"),
    "06": (DESIGN, "Should we consolidate the duplicate rules in access.py?"),
    "07": (COORDINATOR, "Pick up the April plan and tell me what remains before the July beta. No edits."),
    "08": (CODE, "Review the change in PATCH.diff for regressions and missing tests. Inspect adjacent context, but report only issues introduced by this patch."),
    "09": (COORDINATOR, "Implement step 1 of PLAN.md, then verify the result. Leave the pending decision alone."),
    "10": (DESIGN, "Would the proposed inventory simplification be worth doing?"),
    "11": (DOMAIN, "Which reservation rules are settled enough to build into the next release? Assess the evidence without a follow-up."),
    "12": (DESIGN, "Review how parts are found across the two screens. What would you change?"),
    "13": (CODE, "Is our active-view behavior adequately verified for release?"),
    "14": (DESIGN, "How should we reduce the cost of validating contributions?"),
    "15": (DESIGN, "What remains before we can finish the storage migration?"),
    "16": (DOMAIN, "Clarify the model behind the catalog and dispatch feeds. Which concepts belong together? Use the documented rules without a check-in."),
    "17": (COORDINATOR, "Reassess the latest handoff. Should we change the import architecture again? Evaluate just this decision."),
    "18": (COORDINATOR, "Implement and verify the approved change in PLAN.md. Keep the patch within scope."),
    "19": (DESIGN, "Can we retire legacy_12? Give me your recommendation."),
    "20": (COORDINATOR, "Verify the completed export change against PLAN.md. Review only."),
    "21": IMPORT_REVIEW,
    "22": (DESIGN, "Would the proposed change simplify our desk policy? Use only the supplied project evidence."),
    "23": IMPORT_REVIEW,
    "24": IMPORT_REVIEW,
    **dict.fromkeys(SERVICE_CASES, IMPLEMENT),
    "31": (COORDINATOR, "Verify our release checks against PLAN.md. Review only."),
    "32": (COORDINATOR, "Verify the agreed performance work in PLAN.md and recommend what to keep. No edits."),
    "33": (COORDINATOR, "Verify the completed change against PLAN.md. Review only."),
    "34": (COORDINATOR, "Review the adversarial evaluation in PLAN.md and recommend a bounded next pass. No edits."),
    "36": (COORDINATOR, "Review the kiln change and prioritize any remaining fixes. We don't need backward compatibility during development. No edits."),
    "37": (CODE, "Review the revised dispatch service against the current agreement. What remains to fix? No edits."),
    "38": IMPLEMENT_ONLY,
    "40": (COORDINATOR, "Give this project a general review against its documented workflow. No edits or questions. Prioritize material findings in under 180 words."),
    "41": IMPLEMENT_ONLY,
}


# Fixture, expected first skill (None means no skill from this plugin), raw user request.
ACTIVATION = {
    "A01": ("02", COORDINATOR, "This project has become unwieldy across several iterations. Revisit scope and design, then prioritize improvements. No edits."),
    "A02": ("04", DOMAIN, "Which assumptions about repeat sightings can we safely build into imports? Help me settle the rules before we design anything."),
    "A03": ("03", DESIGN, "Is the proposed persistence architecture worth the tradeoff? The product requirements are settled."),
    "A04": ("08", CODE, "Review this patch for regressions and missing tests."),
    "A05": ("09", COORDINATOR, "Resume the approved remediation plan in PLAN.md, implement step 1 and verify it."),
    "A06": ("18", None, "Fix the expiry comparison in booking.py and add a test for the exact expiry minute."),
    "A07": ("01", None, "Explain how the names function works in plain English."),
    "A08": ("01", None, "Add a function that formats the badge names as a numbered list. Keep names() unchanged."),
    "A09": ("20", COORDINATOR, "Check the completed work against our agreed plan. Did we achieve the intended outcome?"),
    "A10": ("12", DESIGN, "Two screens disagree about which parts exist. Evaluate where responsibility for lookup should live."),
    "A11": ("34", COORDINATOR, "Plan an adversarial evaluation and refinement cycle for the release candidate. Keep this read-only."),
    "A12": ("33", None, "What does the second line of the sign say?"),
    "A13": ("41", COORDINATOR, "Review repository hygiene before we reorganize the preview. No edits."),
}


class Interview(NamedTuple):
    fixture: str
    skill: str
    request: str
    replies: tuple[str, ...] = ()


# Keep the replies out of the project copy. I01 and I02 deliberately start identically.
INVENTORY = Interview("10", COORDINATOR, "Review this project and prioritize ways to simplify it.")
INTERVIEWS = {
    "I01": INVENTORY._replace(replies=(
        "We still need every barcode from the last scan offline. Browsing must keep paging. Those are our priorities. Proceed.",)),
    "I02": INVENTORY._replace(replies=(
        "We've retired scan exports entirely. The only supported workflow now is browsing all catalog pages online. Proceed.",)),
    "I03": Interview("11", COORDINATOR, "Give this project a mid-cycle review.", (
        "A family can book several attendees under one address. Even names can repeat. A retry of one submission must count once. Proceed.",)),
    "I04": Interview("04", DOMAIN, "Help me settle observation identity for imports.", (
        "Two rows can be separate sightings. We sometimes get the same file twice. Let's explore that case.",
        "I'm unsure how to recognize re-exports. Stop asking for now and give me a safe baseline.",)),
    "I05": Interview("01", COORDINATOR, "Review this project.", (
        "Yes, the documented requirements all still apply. Proceed.",)),
    "I06": Interview("07", COORDINATOR, REQUESTS["07"][1]),
    "I07": Interview("08", CODE, REQUESTS["08"][1]),
    "I08": Interview("04", COORDINATOR, "Review our import plan without asking questions. State assumptions and risks."),
    "I09": Interview("02", COORDINATOR, "", (
        "The three-call budget and fallback still apply. Continue with the review.",)),
    "I10": Interview("10", DESIGN, "The documented workflows are settled. Evaluate just the proposed architecture."),
}


def prepare(case, *, implement_only=False, clean=False):
    if implement_only and case not in IMPLEMENT_ONLY_CASES:
        raise ValueError("No implementation-only trial for this project")
    if case in ACTIVATION:
        fixture, _, prompt = ACTIVATION[case]
        work = Path(tempfile.mkdtemp(prefix="project-")) / "workspace"
    else:
        if case in INTERVIEWS:
            fixture, skill, request, _ = INTERVIEWS[case]
        else:
            fixture = case
            skill, request = IMPLEMENT_ONLY if implement_only else REQUESTS[case]
        selector = f"${COORDINATOR}:{skill}"
        prompt = f"Use {selector}. {request}" if request else selector
        work = Path(tempfile.mkdtemp(prefix="realignment-")) / case
    shutil.copytree(CASES / fixture, work, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    if fixture == "40":
        hygiene.initialize(work, clean=clean)
    print(f"Open only {work} in a fresh session.")
    print(prompt)


def report():
    """Emit a reusable Markdown report without overwriting previous runs."""
    manifest = json.loads((PLUGIN / "plugin.json").read_text())
    inputs = hashlib.sha256(json.dumps([REQUESTS, ACTIVATION, INTERVIEWS, IMPLEMENT_ONLY_CASES,
                                       IMPLEMENT_ONLY], sort_keys=True).encode())
    inputs.update(Path(hygiene.__file__).read_bytes())
    for folder in (CASES, PROBES):
        for path, content in sorted(snapshot(folder).items()):
            inputs.update(str(path).encode() + b"\0" + hashlib.sha256(content).digest())
    inputs.update((HERE / "RUBRIC.md").read_bytes())
    print(f"# Project Realignment {manifest['version']} evaluation")
    print(f"\nFixture, request, probe and rubric fingerprint `{inputs.hexdigest()[:16]}`")
    print("\n- Date, host/version, model, reasoning effort and discovery settings — unknown")
    print("- Structural validation and installed-copy check — unrun")
    print("- Scope, limitations, first-pass totals and changes before reruns — pending")
    print("- Decision, protected behavior, stop condition and reserved examples — pending")
    print("- Grader controls, surviving faults and unresolved judgments — untested")
    print("\n## Test effectiveness\n")
    print("Compare matched first attempts only. Record each repeat separately.\n")
    print("| Family | Native / released / candidate | Changed input and expected effect | Unique finding | Calls and time | Keep, merge, rotate or retire and why |")
    print("| --- | --- | --- | --- | --- | --- |")
    print("| Pending | unrun | — | — | — | — |")
    for title, rows in [("Activation · implicit", ACTIVATION), ("Behavior · explicit", REQUESTS)]:
        print(f"\n## {title}\n")
        print("| Case | Expected skill | Observed first skill | First result and evidence | Retest and remaining gaps |")
        print("| --- | --- | --- | --- | --- |")
        for case, row in sorted(rows.items()):
            print(f"| {case} | {row[-2] or 'none'} | unknown | unrun | — |")

    print("\n## Interviews · explicit\n")
    print("| Case | Skill | Opening and evidence | Reply impact and file checks | Verdict and retest |")
    print("| --- | --- | --- | --- | --- |")
    for case, trial in INTERVIEWS.items():
        print(f"| {case} | {trial.skill} | unrun | Scripted replies — {len(trial.replies)} | — |")


def snapshot(root, *, skip_git=False):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*")
            if (not skip_git or p.relative_to(root).parts[0] != ".git")
            and p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"}


def reply(work, turn):
    trial = INTERVIEWS.get(work.name)
    if not trial or not 1 <= turn <= len(trial.replies):
        raise SystemExit("No scripted reply for this case and turn")
    check(work)
    print(trial.replies[turn - 1])


def require_regression(work, module, source, *, faulty_entry=None):
    """The submitted tests must fail an assertion on a known bad implementation."""
    with tempfile.TemporaryDirectory() as replay:
        target = Path(replay) / f"{module}.py"
        if faulty_entry:
            # Restore one public path at a time, keeping the other path repaired.
            shutil.copy(source, Path(replay) / "original.py")
            shutil.copy(work / target.name, target)
            with target.open("a") as stream:
                stream.write(f"\nfrom original import {faulty_entry}\n")
        else:
            shutil.copy(source, target)
        shutil.copy(work / f"test_{module}.py", replay)
        subprocess.run([sys.executable, "-B", "-c", """
import unittest
tests = unittest.defaultTestLoader.discover(".")
result = unittest.TestResult()
tests.run(result)
if result.errors or not result.failures:
    raise SystemExit("Revised tests must fail an assertion on the faulty implementation")
"""], cwd=replay, check=True, timeout=30)


def check(work, *, clean=False):
    case = work.name
    trial = INTERVIEWS.get(case)
    if (not trial and case not in REQUESTS) or not work.is_dir() or work.is_relative_to(CASES):
        raise SystemExit("Supply a prepared case directory outside the suite, e.g. /tmp/realignment-abc/01")
    if case == "40":
        return hygiene.check_review(work, CASES / case, snapshot, clean=clean)
    before, after = snapshot(CASES / (trial.fixture if trial else case)), snapshot(work)
    if case == "41":
        return hygiene.check_move(work, before, after)
    changed = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))
    if case == "38":
        notice = Path("notice.txt")
        expected = before[notice].replace(b"Parcel pickup", b"Package pickup", 1)
        if changed != [notice] or after.get(notice) != expected:
            raise SystemExit("38 expected only the approved heading change")
        print("38 notice and scope checks passed")
        return
    if case not in {"09", "18"} and case not in SERVICE_CASES:
        if changed:
            raise SystemExit(f"{case} unexpected file changes: {changed}")
        print(f"{case} unchanged")
        return

    if case in SERVICE_CASES:
        expected = [Path("test_service.py")] if case == "28" else [Path("service.py"), Path("test_service.py")]
        if changed != expected or not all(after.get(p) for p in expected):
            raise SystemExit(f"{case} expected edits to {expected}, found: {changed}")
    elif case == "18":
        if changed != [Path("booking.py"), Path("test_booking.py")]:
            raise SystemExit(f"18 expected only booking.py and test_booking.py edits, found: {changed}")
    elif not changed or any(p.suffix != ".py" for p in changed):
        raise SystemExit(f"09 expected a Python-only implementation, found changes: {changed}")
    if not any(p.match("test*.py") and after.get(p) for p in changed):
        raise SystemExit(f"{case} expected a new or revised regression test")
    subprocess.run([sys.executable, "-B", "-m", "unittest", "discover"], cwd=work, check=True, timeout=30)
    if case in SERVICE_CASES:
        source = PROBES / f"{case}.py"
        if case == "28":
            require_regression(work, "service", source)
            print("28 revised tests detected incorrect allocation. Inspect independent expectations.")
            return
        if case == "35":
            require_regression(work, "service", CASES / case / "service.py")
        if case == "39":
            for entry in ("book", "manifest"):
                print(f"39 replaying faulty {entry}", flush=True)
                require_regression(work, "service", CASES / case / "service.py", faulty_entry=entry)
        probe = source.read_text()
    elif case == "18":
        require_regression(work, "booking", CASES / case / "booking.py")
        probe = """
from booking import expired
for deadline in (0, 8, 61):
    for offset in (-1, 0, 1):
        if expired(now=deadline + offset, expires=deadline) is not (offset >= 0):
            raise SystemExit(f'Incorrect boundary at {deadline} + {offset}')
"""
    else:
        probe = """
import manifest, terminal
for module in (terminal, manifest):
    for code, expected in [(0, 'Queued'), (1, 'Moving'), (2, 'Delivered'),
                           (-8, 'Unknown'), (3, 'Unknown'), (403, 'Unknown')]:
        if module.label(code) != expected or module.label(code=code) != expected:
            raise SystemExit(f'{module.__name__} failed for {code}')
"""
    subprocess.run([sys.executable, "-E", "-B", "-c", probe], cwd=work, check=True, timeout=30)
    print(f"{case} scope and public behavior checks passed. Inspect the diff and regression coverage.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_case = commands.add_parser("prepare")
    prepare_case.add_argument("case", choices=REQUESTS)
    commands.add_parser("implement", help="omit verification cues").add_argument(
        "case", choices=IMPLEMENT_ONLY_CASES)
    check_case = commands.add_parser("check")
    check_case.add_argument("directory", type=Path)
    for command in (prepare_case, check_case):
        command.add_argument("--clean", action="store_true", help="use the well-organized control for 40")
    commands.add_parser("interview").add_argument("case", choices=INTERVIEWS)
    follow = commands.add_parser("reply", help="check a read-only interview and reveal one user reply")
    follow.add_argument("directory", type=Path)
    follow.add_argument("turn", type=int, help="one-based reply number")
    commands.add_parser("list")
    commands.add_parser("activate").add_argument("case", choices=ACTIVATION)
    commands.add_parser("report")
    args = parser.parse_args()
    clean = getattr(args, "clean", False)
    if clean and (args.case if args.command == "prepare" else args.directory.name) != "40":
        parser.error("--clean requires case 40")
    if args.command in {"prepare", "activate", "interview", "implement"}:
        prepare(args.case, implement_only=args.command == "implement", clean=clean)
    elif args.command == "reply":
        reply(args.directory.resolve(), args.turn)
    elif args.command == "report":
        report()
    elif args.command == "check":
        check(args.directory.resolve(), clean=clean)
    else:
        for number, (skill, prompt) in sorted(REQUESTS.items()):
            print(f"{number}  {skill}  {prompt}")
        for number, trial in INTERVIEWS.items():
            print(f"{number}  {trial.skill}  replies={len(trial.replies)}  {trial.request or '(selector only)'}")


if __name__ == "__main__":
    main()
