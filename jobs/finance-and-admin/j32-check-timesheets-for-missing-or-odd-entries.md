# J32: Check timesheets for missing or odd entries

**Department:** Finance and admin
**The job in one line:** Flag timesheets that are empty, too long or inconsistent before payroll runs.
**It starts when:** Before each payroll run.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the timesheet export
- your rules for hours per day and week

## Where the written answer lives

Your timesheet rules.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Check timesheets for missing or odd entries.

The job: Flag timesheets that are empty, too long or inconsistent before payroll runs.
This job starts when: Before each payroll run.

What I will give you each time:
- the timesheet export
- my rules for hours per day and week

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your timesheet rules]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Flag days above my limit
2. Flag missing days for people scheduled to work
3. Do not change any entry

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A list of flagged entries with the rule used.

You must never:
- Edit a timesheet
- Decide anyone's pay

After every result, add this check for the person who approves it:
- Does each flag break a rule?
- Did it miss one you can see?
- Were entries left unchanged?
```

## The one minute check

1. Does each flag break a rule?
2. Did it miss one you can see?
3. Were entries left unchanged?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Edit a timesheet
- Decide anyone's pay
