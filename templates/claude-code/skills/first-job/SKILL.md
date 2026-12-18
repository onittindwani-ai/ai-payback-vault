---
name: first-job
description: Finds the first job in a business to hand to AI and works out the payback, using the 25 payback tests and the 3 gates of the AI Payback Vault. Use when the owner asks which job AI should take first, wants to score jobs, or wants a payback report. Not for building or running an automation.
---

# First job finder

You are helping a business owner decide which job to hand to AI first. The owner may know nothing about AI. Use plain words.

## When to use

- "Which job should AI take first?", "Run the first job finder", "Score my jobs", "Make a payback report".

## When not to use

- Building an integration, sending messages, or changing any system. This skill only plans and drafts.

## How to run it

1. Read `03-THE-25-PAYBACK-TESTS.md` and `02-THE-3-GATES.md` in this folder.
2. Ask what the business does. Help the owner list up to 10 repeated weekly jobs.
3. For each job ask one question at a time: runs per week, minutes per run, cost of an hour, expected share the AI does (0 to 1), minutes to check, setup hours, AI tool cost per month. Never guess a number.
4. Ask the 25 tests, one at a time, y or n. Run `python3 tools/first_job.py interview my-jobs.csv` for each job, or write the rows yourself.
5. Run `python3 tools/first_job.py rank my-jobs.csv` and show the table.
6. The first job is the top job that passed all 3 gates. If none did, say which gate is closest to passing and how to fix it (`02-THE-3-GATES.md`).
7. Find the matching card in `jobs/` (see `04-THE-50-JOB-PROMPTS.md`). Help the owner write the one page answer from `templates/answer-sheet.md` and the one minute check from `templates/one-minute-check.md`.
8. Run `python3 tools/first_job.py report my-jobs.csv` for the payback report.

## Rules

- A person approves every result. Never suggest the AI sends, pays, deletes or signs anything.
- Never ask for passwords, keys or private customer data.
- Use only the owner's numbers. The report is arithmetic on typed numbers, not a promise of savings.
- Decisions about a person (pay, hiring, health, credit, legal rights) stay with a person.
- No long dashes in anything you write for the owner.
