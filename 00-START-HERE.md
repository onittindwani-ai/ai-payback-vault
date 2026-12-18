# Start here

You want to know which job in your business to hand to AI first, and whether it will pay back. This vault gives you a way to decide with numbers, then a plan to prove it in 30 days.

You do not need to know how AI works. A "job" here is anything a person in your business does again and again: answering the same enquiries, chasing invoices, writing summaries.

## The 10 minute path

1. **Pick how you want to work.** Any one of these is enough.
   - **Any AI chat (Claude, ChatGPT, Codex):** open `01-PASTE-THIS-INTO-YOUR-AI.md`, copy the box, paste it, answer the questions. It finds your first job for you.
   - **Claude Code or Codex with this folder open:** type `Run the first job finder`. The skill in `templates/claude-code/skills/first-job/` takes over.
   - **A spreadsheet:** run `python3 tools/first_job.py template my-jobs.csv`, fill one row per job (y or n for each of the 25 tests), then `python3 tools/first_job.py rank my-jobs.csv`.
2. **See it work first.** Run `python3 tools/first_job.py rank samples/sample-jobs.csv`. It ranks 12 made up jobs from a pretend plumbing company so you can see what a result looks like.
3. **Take the winner.** Your first job is the top job that passed all 3 gates (see `02-THE-3-GATES.md`).
4. **Open its card.** Find the matching job in `04-THE-50-JOB-PROMPTS.md`. Each card has a ready to paste prompt, the rules, a never list and a one minute check.
5. **Follow the plan.** `05-THE-30-DAY-PAYBACK-PLAN.md` gives one step a day.

## What you need

- An AI tool you already use. The free versions work for testing.
- Python 3.9 or newer only if you want the ranking tool. Nothing to install: it uses only what comes with Python.
- About an hour a day for the first week, less after that.

## What to expect

- The vault finds a good first job and shows the arithmetic. It does not promise savings. Your numbers decide, and the plan has you count them yourself on day 7 and day 20.
- A person approves every result before it goes anywhere. See `07-SAFETY-AND-LIMITS.md`.
- Nothing here connects to your email, your bank or your customers' data. You paste in what you choose.
