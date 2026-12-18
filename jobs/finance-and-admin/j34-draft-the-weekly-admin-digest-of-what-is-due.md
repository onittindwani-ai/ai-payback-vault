# J34: Draft the weekly admin digest of what is due

**Department:** Finance and admin
**The job in one line:** Build one list of what is due this week from your lists and calendar notes.
**It starts when:** Monday morning.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- your task list
- your calendar notes
- your recurring duties list

## Where the written answer lives

Your recurring duties list.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Draft the weekly admin digest of what is due.

The job: Build one list of what is due this week from my lists and calendar notes.
This job starts when: Monday morning.

What I will give you each time:
- my task list
- my calendar notes
- my recurring duties list

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your recurring duties list]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Sort by due date
2. Put overdue items first
3. Add the owner of each item

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: One page digest.

You must never:
- Mark a task done
- Invent a deadline

After every result, add this check for the person who approves it:
- Is anything overdue missing?
- Are owners named?
- Are dates right?
```

## The one minute check

1. Is anything overdue missing?
2. Are owners named?
3. Are dates right?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Mark a task done
- Invent a deadline
