"""Reads the three data files of the AI Payback Vault.

Usage (from other tools):
    from vault_data import load_payback_tests, load_jobs, load_plan

What it does: turns data/tests.txt, data/jobs.txt and data/plan.txt into plain Python lists,
and raises a clear error when a line is broken. Standard library only.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


class DataError(ValueError):
    """Raised when a data file has a broken line."""


def _lines(name):
    path = DATA / name
    return [(i, ln.rstrip("\n")) for i, ln in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
            if ln.strip() and not ln.lstrip().startswith("#")]


def load_payback_tests():
    tests = []
    for n, line in _lines("tests.txt"):
        parts = [p.strip() for p in line.split(" | ")]
        if len(parts) != 6:
            raise DataError(f"data/tests.txt line {n}: expected 6 parts, found {len(parts)}")
        tid, group, gate, question, why, check = parts
        if not re.fullmatch(r"T\d\d", tid):
            raise DataError(f"data/tests.txt line {n}: bad id {tid!r}")
        tests.append({"id": tid, "group": group, "gate": gate.lower() == "yes",
                      "question": question, "why": why, "check": check})
    return tests


def load_plan():
    days = []
    for n, line in _lines("plan.txt"):
        parts = [p.strip() for p in line.split(" | ")]
        if len(parts) != 4 or not parts[0].isdigit():
            raise DataError(f"data/plan.txt line {n}: expected Day | Title | Do | Done when")
        days.append({"day": int(parts[0]), "title": parts[1], "do": parts[2], "done": parts[3]})
    return days


JOB_KEYS = ["ID", "Dept", "Job", "Line", "Trigger", "Inputs", "Answer", "Rules", "Output", "Checks", "Never"]


def load_jobs():
    text = (DATA / "jobs.txt").read_text(encoding="utf-8")
    jobs = []
    for block in re.split(r"\n\s*\n", text):
        fields = {}
        for ln in block.splitlines():
            if not ln.strip() or ln.lstrip().startswith("#"):
                continue
            key, _, value = ln.partition(": ")
            fields[key.strip()] = value.strip()
        if not fields:
            continue
        missing = [k for k in JOB_KEYS if k not in fields]
        if missing:
            raise DataError(f"job {fields.get('ID', '?')}: missing {', '.join(missing)}")
        jobs.append({
            "id": fields["ID"], "dept": fields["Dept"], "job": fields["Job"], "line": fields["Line"],
            "trigger": fields["Trigger"], "inputs": [s.strip() for s in fields["Inputs"].split(";")],
            "answer": fields["Answer"], "rules": [s.strip() for s in fields["Rules"].split("|")],
            "output": fields["Output"], "checks": [s.strip() for s in fields["Checks"].split("|")],
            "never": [s.strip() for s in fields["Never"].split("|")],
        })
    return jobs


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
