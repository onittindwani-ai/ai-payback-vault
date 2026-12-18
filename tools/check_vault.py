"""Checks that the Vault is complete and honest before you use it or share it.

Usage:
    python3 tools/check_vault.py

What it does: counts the tests, job prompts and plan days, checks every job card has every part, checks
the generated documents are up to date, and scans every text file for long dashes, private paths, keys and
personal links. Prints the counts that the README promises. Exit code 0 means everything passed.
"""
import contextlib
import io
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_docs  # noqa: E402
from vault_data import ROOT, load_jobs, load_plan, load_payback_tests  # noqa: E402

PROMISED = {"tests": 25, "jobs": 50, "days": 30}
SKIP_DIRS = {".git", "__pycache__", "results"}
LONG_DASHES = ("—", "–")
PRIVATE_PATTERNS = [r"/Users/", r"drive\.google\.com", r"docs\.google\.com", r"notion\.so", r"sk-[A-Za-z0-9]{20,}",
                    r"AKIA[0-9A-Z]{12,}", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}"]


def text_files():
    for path in ROOT.rglob("*"):
        if path.is_file() and not (set(path.relative_to(ROOT).parts) & SKIP_DIRS) and path.suffix in (
                ".md", ".txt", ".py", ".csv", ".yml", ".json", ".example", ""):
            yield path


def problems():
    found = []
    tests, jobs, days = load_payback_tests(), load_jobs(), load_plan()
    if len(tests) != PROMISED["tests"]:
        found.append(f"Expected {PROMISED['tests']} tests, found {len(tests)}.")
    if [t["id"] for t in tests] != [f"T{n:02d}" for n in range(1, len(tests) + 1)]:
        found.append("Test ids are not T01, T02, T03 in order.")
    if [t["id"] for t in tests if t["gate"]] != ["T01", "T02", "T03"]:
        found.append("Exactly T01, T02 and T03 must be the gates.")
    if len(jobs) != PROMISED["jobs"]:
        found.append(f"Expected {PROMISED['jobs']} jobs, found {len(jobs)}.")
    if [j["id"] for j in jobs] != [f"J{n:02d}" for n in range(1, len(jobs) + 1)]:
        found.append("Job ids are not J01, J02, J03 in order.")
    for j in jobs:
        if len(j["rules"]) != 3 or len(j["checks"]) != 3 or len(j["never"]) != 2 or len(j["inputs"]) < 2:
            found.append(f"{j['id']}: needs 3 rules, 3 checks, 2 never lines and at least 2 inputs.")
        for key in ("line", "trigger", "answer", "output"):
            if len(j[key]) < 12:
                found.append(f"{j['id']}: '{key}' is too short.")
    if len({j["job"] for j in jobs}) != len(jobs):
        found.append("Two jobs share a name.")
    if [d["day"] for d in days] != list(range(1, PROMISED["days"] + 1)):
        found.append(f"The plan must run day 1 to day {PROMISED['days']} with no gap.")
    cards = list((ROOT / "jobs").rglob("*.md"))
    with_prompt = [c for c in cards if "```text" in c.read_text(encoding="utf-8") and "[PASTE YOUR WRITTEN ANSWER HERE" in c.read_text(encoding="utf-8")]
    if len(cards) != PROMISED["jobs"] or len(with_prompt) != PROMISED["jobs"]:
        found.append(f"Expected {PROMISED['jobs']} job cards with a prompt, found {len(cards)} cards and {len(with_prompt)} prompts.")
    quiet = io.StringIO()
    with contextlib.redirect_stdout(quiet):
        stale = build_docs.main(["--check"]) != 0
    if stale:
        found.append("Generated documents are out of date.")
    for path in text_files():
        text = path.read_text(encoding="utf-8", errors="ignore")
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith("tools/check_vault.py") or rel.startswith("tests/"):
            continue
        if any(d in text for d in LONG_DASHES):
            found.append(f"{rel}: contains a long dash.")
        for pattern in PRIVATE_PATTERNS:
            if re.search(pattern, text):
                found.append(f"{rel}: matches the private pattern {pattern}.")
    return found


def main():
    issues = problems()
    counts = f"{PROMISED['tests']} payback tests, {PROMISED['jobs']} job prompts, {PROMISED['days']} plan days"
    if issues:
        print("Problems found:")
        for i in issues:
            print("- " + i)
        return 1
    print(f"OK: {counts}. Every card has its prompt. No long dashes, private paths or keys.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
