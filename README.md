# AI Payback Vault

**Find the first job to hand to AI, then prove it pays back in 30 days.**

Most businesses try AI on whatever job comes to mind first. PwC's 2026 CEO survey (4,454 CEOs) reported that 56 percent had seen no significant financial benefit from AI so far (see `docs/FACTS-AND-SOURCES.md`). One reason may be that AI was never given a job that could pay back. This vault helps you choose the job with numbers, test it safely, and measure the result.

## What is inside

| What | How many | Where |
| --- | --- | --- |
| Ready to paste AI job prompts, in 7 departments | 50 | `jobs/`, listed in `04-THE-50-JOB-PROMPTS.md` |
| Payback tests with a 100 point score and 3 gates | 25 | `03-THE-25-PAYBACK-TESTS.md` |
| Day by day payback plan | 30 days | `05-THE-30-DAY-PAYBACK-PLAN.md` |
| First job finder and payback calculator | 1 tool | `tools/first_job.py` |
| Claude Code skill, 3 commands and a Codex snippet | 1 skill | `templates/` |
| Templates: written answer, one minute check, payback report, miss log | 4 | `templates/` |
| A made up sample company to practise on | 12 jobs | `samples/` |

Every card has the prompt written out, the rules, a never list and a one minute check. Nothing connects to your systems. You paste in what you choose.

## Start in 10 minutes

1. Open `00-START-HERE.md`.
2. Paste `01-PASTE-THIS-INTO-YOUR-AI.md` into any AI chat, or open this folder in Claude Code or Codex and say: `Run the first job finder`.
3. Take your first job, open its card, and follow the plan.

To see the tool work before you use your own jobs:

```bash
python3 tools/first_job.py rank samples/sample-jobs.csv
```

## Safety first

A person approves every result. The AI drafts, labels and lists. It never sends, pays, deletes or signs. Read `07-SAFETY-AND-LIMITS.md` before you paste anything.

## Check the vault

```bash
python3 -m unittest discover -s tests
python3 tools/check_vault.py
```

The second command prints the counts promised above.

## License

MIT. Copyright (c) 2026 Onit Tindwani.
