"""Finds the first job to hand to AI and works out when it pays back.

Usage:
    python3 tools/first_job.py template [my-jobs.csv]      make an empty jobs file
    python3 tools/first_job.py interview [my-jobs.csv]     answer the 25 tests for one job, it is added to the file
    python3 tools/first_job.py rank my-jobs.csv            rank your jobs, best first job on top
    python3 tools/first_job.py report my-jobs.csv [--job NAME] [--out FILE]   one page report for a job
    python3 tools/first_job.py tests                       print the 25 tests

What it does: scores each job on the 25 payback tests (4 points each, 100 in total). A job can only be
your FIRST job if it passes the 3 gates: T01 (20 runs a week), T02 (the right answer is written down)
and T03 (a person can check the result in a minute). Then it works out the payback in weeks.
Your numbers are used exactly as you type them. Nothing leaves your computer. Standard library only.
"""
import argparse
import csv
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vault_data import load_payback_tests  # noqa: E402

POINTS_PER_TEST = 4
GATES = ("T01", "T02", "T03")
NUMBER_COLUMNS = ["runs_per_week", "minutes_per_run", "hourly_cost", "ai_share", "check_minutes",
                  "setup_hours", "monthly_ai_cost"]
TEST_IDS = [t["id"] for t in load_payback_tests()]
COLUMNS = ["job"] + NUMBER_COLUMNS + TEST_IDS
WEEKS_PER_MONTH = 52 / 12


class JobsFileError(ValueError):
    """Raised when the jobs file has a missing column or a value that cannot be read."""


def parse_yes_no(value, job, test_id):
    v = (value or "").strip().lower()
    if v in ("y", "yes"):
        return True
    if v in ("n", "no"):
        return False
    raise JobsFileError(f"Job '{job}', {test_id}: write y or n (found '{value}').")


def parse_number(value, job, column):
    try:
        number = float(str(value).strip())
    except ValueError:
        raise JobsFileError(f"Job '{job}', {column}: write a number (found '{value}').") from None
    if number < 0:
        raise JobsFileError(f"Job '{job}', {column}: the number cannot be negative.")
    return number


def load_jobs_csv(path):
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise JobsFileError("The file is missing these columns: " + ", ".join(missing)
                                + ". Make a fresh file with: python3 tools/first_job.py template")
        rows = []
        for raw in reader:
            name = (raw.get("job") or "").strip()
            if not name:
                continue
            row = {"job": name}
            for column in NUMBER_COLUMNS:
                row[column] = parse_number(raw[column], name, column)
            if not 0 <= row["ai_share"] <= 1:
                raise JobsFileError(f"Job '{name}', ai_share: write a share between 0 and 1, like 0.6.")
            row["answers"] = {t: parse_yes_no(raw[t], name, t) for t in TEST_IDS}
            rows.append(row)
    if not rows:
        raise JobsFileError("The file has no jobs yet. Add a row, or run: python3 tools/first_job.py interview")
    return rows


def score(answers):
    points = sum(POINTS_PER_TEST for ok in answers.values() if ok)
    failed = [g for g in GATES if not answers[g]]
    return {"points": points, "gates_passed": not failed, "failed_gates": failed}


def payback(row):
    """Money maths. Every input is yours. Returns hours and money per month and weeks to pay back."""
    runs_per_month = row["runs_per_week"] * WEEKS_PER_MONTH
    net_minutes = max(0.0, row["minutes_per_run"] * row["ai_share"] - row["check_minutes"])
    hours_saved = runs_per_month * net_minutes / 60
    value = hours_saved * row["hourly_cost"]
    net_month = value - row["monthly_ai_cost"]
    setup_cost = row["setup_hours"] * row["hourly_cost"]
    weeks = None
    if net_month > 0:
        weeks = setup_cost / (net_month / WEEKS_PER_MONTH)
    return {"net_minutes_per_run": net_minutes, "hours_saved_month": hours_saved, "value_month": value,
            "net_month": net_month, "setup_cost": setup_cost, "payback_weeks": weeks}


def rank(rows):
    result = []
    for row in rows:
        s, p = score(row["answers"]), payback(row)
        result.append({**row, **s, **p})
    result.sort(key=lambda r: (not r["gates_passed"], -r["points"],
                               r["payback_weeks"] if r["payback_weeks"] is not None else 1e9, r["job"]))
    return result


def warnings(answers):
    notes = []
    if not answers["T22"]:
        notes.append("This job ends in a decision about a person. Let the AI draft, and let a person decide.")
    if not answers["T19"]:
        notes.append("Check you are allowed to share this information with an AI tool before you paste anything.")
    if not answers["T15"]:
        notes.append("Name the person who approves each result before it goes out.")
    return notes


def fmt_weeks(weeks):
    return "never" if weeks is None else f"{weeks:.1f}"


def print_rank(ranked, out=print):
    out(f"{'#':>2}  {'Job':<38} {'Score':>5}  {'Gates':<14} {'Hours saved/mo':>14}  {'Payback weeks':>13}")
    for i, r in enumerate(ranked, 1):
        gates = "all 3 passed" if r["gates_passed"] else "failed " + ",".join(r["failed_gates"])
        out(f"{i:>2}  {r['job'][:38]:<38} {r['points']:>5}  {gates:<14} {r['hours_saved_month']:>14.1f}  {fmt_weeks(r['payback_weeks']):>13}")
    first = next((r for r in ranked if r["gates_passed"]), None)
    out("")
    if first:
        out(f"Your first job: {first['job']} (score {first['points']} out of 100).")
        for note in warnings(first["answers"]):
            out("Note: " + note)
    else:
        out("No job passed all 3 gates yet. Pick the job closest to passing and fix the failed gate first:")
        out("write the answer down (T02), cut the check to a minute (T03), or find a job that runs 20 times a week (T01).")


def write_template(path):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        csv.writer(handle).writerow(COLUMNS)


def append_row(path, name, numbers, answers):
    path = pathlib.Path(path)
    if not path.exists():
        write_template(path)
    with open(path, "a", newline="", encoding="utf-8") as handle:
        csv.writer(handle).writerow([name] + [numbers[c] for c in NUMBER_COLUMNS]
                                    + ["y" if answers[t] else "n" for t in TEST_IDS])


def ask_number(prompt, inp, out):
    while True:
        text = inp(prompt).strip()
        try:
            value = float(text)
            if value >= 0:
                return value
        except ValueError:
            pass
        out("Please type a number like 12 or 0.5.")


def interview(path, inp=input, out=print):
    tests = load_payback_tests()
    name = inp("Name of the job (for example: Reply to new enquiries): ").strip()
    if not name:
        out("A job needs a name.")
        return None
    numbers = {
        "runs_per_week": ask_number("How many times a week does this job run? ", inp, out),
        "minutes_per_run": ask_number("How many minutes does one run take by hand? ", inp, out),
        "hourly_cost": ask_number("What does one hour of this person's time cost you? ", inp, out),
        "ai_share": 0.0, "check_minutes": 0.0, "setup_hours": 0.0, "monthly_ai_cost": 0.0,
    }
    while True:
        share = ask_number("What share of the work do you expect the AI to do, from 0 to 1 (0.6 means 60 percent)? ", inp, out)
        if share <= 1:
            numbers["ai_share"] = share
            break
        out("Please type a share between 0 and 1.")
    numbers["check_minutes"] = ask_number("How many minutes will checking one result take? ", inp, out)
    numbers["setup_hours"] = ask_number("How many hours will setup take? ", inp, out)
    numbers["monthly_ai_cost"] = ask_number("What will the AI tool cost per month? ", inp, out)
    out("\nNow the 25 tests. Answer y or n.\n")
    answers = {}
    for t in tests:
        while True:
            reply = inp(f"{t['id']}{' (GATE)' if t['gate'] else ''}: {t['question']} ").strip().lower()
            if reply in ("y", "yes", "n", "no"):
                answers[t["id"]] = reply.startswith("y")
                break
            out("Please type y or n.")
    append_row(path, name, numbers, answers)
    s = score(answers)
    out(f"\nScore for '{name}': {s['points']} out of 100.")
    out("All 3 gates passed." if s["gates_passed"] else "Failed gates: " + ", ".join(s["failed_gates"]))
    out(f"Saved to {path}. Run: python3 tools/first_job.py rank {path}")
    return name


def report_text(r):
    weeks = fmt_weeks(r["payback_weeks"])
    gate_lines = "\n".join(f"- {g}: {'passed' if r['answers'][g] else 'FAILED'}" for g in GATES)
    miss = [t for t in TEST_IDS if not r["answers"][t]]
    notes = "\n".join(f"- {n}" for n in warnings(r["answers"])) or "- None."
    return f"""# AI payback report: {r['job']}

Score: {r['points']} out of 100. Tests answered no: {', '.join(miss) if miss else 'none'}.

## The 3 gates
{gate_lines}

## Your numbers (every one typed by you)
- Runs per week: {r['runs_per_week']:g}
- Minutes per run by hand: {r['minutes_per_run']:g}
- Share the AI does: {r['ai_share']:g}
- Minutes to check one result: {r['check_minutes']:g}
- Setup hours: {r['setup_hours']:g}
- Cost of one hour of this work: {r['hourly_cost']:g}
- AI tool cost per month: {r['monthly_ai_cost']:g}

## The maths
- Minutes saved per run after checking: {r['net_minutes_per_run']:.1f}
- Hours saved per month: {r['hours_saved_month']:.1f}
- Value of those hours per month: {r['value_month']:.2f}
- Value per month after the AI tool cost: {r['net_month']:.2f}
- Setup cost: {r['setup_cost']:.2f}
- Weeks to pay back the setup: {weeks}

## Notes
{notes}

This is arithmetic on the numbers you typed. It is not a promise of savings. Replace the guesses with your counted numbers on day 20 of the plan.
"""


def pick_job(ranked, name):
    if name:
        for r in ranked:
            if r["job"].lower() == name.lower():
                return r
        raise JobsFileError(f"No job called '{name}' in the file.")
    return next((r for r in ranked if r["gates_passed"]), ranked[0])


def main(argv=None):
    parser = argparse.ArgumentParser(description="Find the first job to hand to AI and when it pays back.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for cmd in ("template", "interview"):
        p = sub.add_parser(cmd)
        p.add_argument("file", nargs="?", default="my-jobs.csv")
    p = sub.add_parser("rank")
    p.add_argument("file")
    p = sub.add_parser("report")
    p.add_argument("file")
    p.add_argument("--job")
    p.add_argument("--out", default="results/first-job-report.md")
    sub.add_parser("tests")
    args = parser.parse_args(argv)
    try:
        if args.cmd == "template":
            write_template(args.file)
            print(f"Wrote {args.file}. Add one row per job, y or n for each test.")
        elif args.cmd == "interview":
            interview(args.file)
        elif args.cmd == "tests":
            for t in load_payback_tests():
                print(f"{t['id']}{' GATE' if t['gate'] else '     '} {t['question']}")
        elif args.cmd == "rank":
            print_rank(rank(load_jobs_csv(args.file)))
        elif args.cmd == "report":
            chosen = pick_job(rank(load_jobs_csv(args.file)), args.job)
            out = pathlib.Path(args.out)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(report_text(chosen), encoding="utf-8")
            print(f"Wrote {out} for '{chosen['job']}'.")
    except JobsFileError as error:
        print("Problem: " + str(error))
        return 2
    except FileNotFoundError as error:
        print(f"Problem: cannot find {error.filename}. Make one with: python3 tools/first_job.py template")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
