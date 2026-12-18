"""Builds the 50 job cards and the three list documents from the files in data/.

Usage:
    python3 tools/build_docs.py            write the files
    python3 tools/build_docs.py --check    exit 1 if a written file is out of date

What it does: data/tests.txt, data/jobs.txt and data/plan.txt are the source of truth. This tool writes
01-PASTE-THIS-INTO-YOUR-AI.md, 03-THE-25-PAYBACK-TESTS.md, 04-THE-50-JOB-PROMPTS.md, 05-THE-30-DAY-PAYBACK-PLAN.md and one card per job
inside jobs/. Edit the data files, then run this tool again. Standard library only.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vault_data import ROOT, load_jobs, load_plan, load_payback_tests, slug  # noqa: E402


def me(text):
    """Turns the owner's side wording into first person, because the prompt is written from the owner."""
    text = re.sub(r"\byour\b", "my", text)
    text = re.sub(r"\bYour\b", "My", text)
    text = re.sub(r"\byou\b", "I", text)
    return re.sub(r"\bYou\b", "I", text)


def bullets(items):
    return "\n".join(f"- {i}" for i in items)


def numbered(items):
    return "\n".join(f"{n}. {i}" for n, i in enumerate(items, 1))


def card_path(job):
    return pathlib.Path("jobs") / slug(job["dept"]) / f"{job['id'].lower()}-{slug(job['job'])}.md"


def render_card(job):
    return f"""# {job['id']}: {job['job']}

**Department:** {job['dept']}
**The job in one line:** {job['line']}
**It starts when:** {job['trigger']}

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

{bullets(job['inputs'])}

## Where the written answer lives

{job['answer'][0].upper() + job['answer'][1:]}.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: {me(job['job'])}.

The job: {me(job['line'])}
This job starts when: {me(job['trigger'])}

What I will give you each time:
{bullets([me(i) for i in job['inputs']])}

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: {job['answer']}]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
{numbered([me(r) for r in job['rules']])}

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: {me(job['output'])}.

You must never:
{bullets([me(n) for n in job['never']])}

After every result, add this check for the person who approves it:
{bullets(job['checks'])}
```

## The one minute check

{numbered(job['checks'])}

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

{bullets(job['never'])}
"""


def render_tests(tests):
    out = ["# The 25 payback tests", "",
           "Answer each test y or n for one job. Each yes is worth 4 points, 100 in total. The first 3 tests are gates: a job must pass all 3 before it can be your first job, whatever its score.", ""]
    group = None
    for t in tests:
        if t["group"] != group:
            group = t["group"]
            out += [f"## {group}", ""]
        gate = " (GATE)" if t["gate"] else ""
        out += [f"### {t['id']}{gate}: {t['question']}", "",
                f"**Why it matters:** {t['why']}", "", f"**How to check in two minutes:** {t['check']}", ""]
    return "\n".join(out)


def render_index(jobs):
    out = ["# The 50 job prompts", "",
           "One card per job. Each card has a ready to paste prompt with the rules, the never list and a one minute check already written. Pick the card that matches your first job, paste your written answer and your good examples where the brackets are, and test it on 20 past cases.", ""]
    dept = None
    for j in jobs:
        if j["dept"] != dept:
            dept = j["dept"]
            count = sum(1 for x in jobs if x["dept"] == dept)
            out += ["", f"## {dept} ({count})", ""]
        out.append(f"- [{j['id']}: {j['job']}]({card_path(j).as_posix()}): {j['line']}")
    return "\n".join(out) + "\n"


def render_plan(days):
    out = ["# The 30 day payback plan", "",
           "One step a day. Most days take under an hour. Week 1 picks the job, week 2 tests it on past cases, week 3 runs it live with a person approving every result, week 4 proves the payback and picks job two.", ""]
    week_titles = {1: "Week 1: pick the job", 2: "Week 2: build and test on past cases", 3: "Week 3: live with approval", 4: "Week 4: prove it and choose job two"}
    last = 0
    for d in days:
        week = 4 if d["day"] >= 22 else (d["day"] - 1) // 7 + 1
        if week != last:
            last = week
            out += ["", f"## {week_titles[week]}", ""]
        out += [f"### Day {d['day']}: {d['title']}", "", d["do"], "", f"**Done when:** {d['done']}", ""]
    return "\n".join(out)


def render_prompt(tests):
    listing = "\n".join(f"{t['id']}{' (GATE)' if t['gate'] else ''}: {t['question']}" for t in tests)
    return f"""# Paste this into your AI

Use any AI chat: Claude, ChatGPT or Codex. You do not need to install anything. Copy everything inside the box, paste it, and answer the questions one at a time. It takes about 20 minutes and ends with your first job, your one page answer and your one minute check.

```text
You are my AI payback coach. Your job is to help me find the first job in my business to hand to AI.

Rules:
- Ask me one question at a time, in plain words.
- Never guess a number. If I do not know it, help me count it.
- Never ask for passwords, keys or private customer details. Describe jobs in general terms.
- A person always checks the AI's results before they go anywhere. Never suggest otherwise.

Step 1. Ask what my business does and who does what each week.
Step 2. Help me list 10 jobs that people repeat every week. For each job ask how many times a week it runs, how many minutes one run takes by hand, and what one hour of that person's time costs me.
Step 3. For each job ask the 25 tests below, one at a time, and I answer y or n. The first three tests are gates.
Step 4. Score each job: 4 points for every y, 100 in total. A job that fails any of the first 3 tests cannot be my first job, whatever its score.
Step 5. Show a table of all jobs ranked best first. Pick the top job that passed all 3 gates and say why.
Step 6. For that job, ask me for the rules in plain words and write my one page written answer.
Step 7. Write my one minute check: 3 things a person looks at to tell a right result from a wrong one.
Step 8. Work out the payback with my numbers: minutes saved per run after checking, hours saved per month, and weeks to pay back the setup. Show the arithmetic.
Step 9. Tell me which job card in the vault matches (J01 to J50, listed in 04-THE-50-JOB-PROMPTS.md) and what to paste where.
Finish with three things I can do tomorrow.

The 25 tests:
{listing}
```

If you use Claude Code or Codex with this folder open, you can skip the paste and say: Run the first job finder. See 00-START-HERE.md.
"""


def outputs():
    tests, jobs, days = load_payback_tests(), load_jobs(), load_plan()
    files = {
        "03-THE-25-PAYBACK-TESTS.md": render_tests(tests),
        "04-THE-50-JOB-PROMPTS.md": render_index(jobs),
        "05-THE-30-DAY-PAYBACK-PLAN.md": render_plan(days),
        "01-PASTE-THIS-INTO-YOUR-AI.md": render_prompt(tests),
    }
    for j in jobs:
        files[card_path(j).as_posix()] = render_card(j)
    return files


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    check = "--check" in argv
    stale = []
    for rel, content in outputs().items():
        target = ROOT / rel
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != content:
                stale.append(rel)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
    if check:
        if stale:
            print("Out of date, run python3 tools/build_docs.py:", ", ".join(stale[:5]))
            return 1
        print("Documents are up to date.")
        return 0
    print(f"Wrote {len(outputs())} files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
