# J50: Turn meeting notes into an action list

**Department:** Reporting and research
**The job in one line:** Pull decisions, tasks and owners out of meeting notes.
**It starts when:** A meeting ends and notes exist.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the meeting notes
- the attendee list

## Where the written answer lives

Your action list format.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Turn meeting notes into an action list.

The job: Pull decisions, tasks and owners out of meeting notes.
This job starts when: A meeting ends and notes exist.

What I will give you each time:
- the meeting notes
- the attendee list

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your action list format]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. List decisions, then tasks with an owner and a date
2. Mark a task with no owner as NO OWNER
3. Copy dates exactly

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A decision list and a task table.

You must never:
- Assign a task to someone who was not named
- Invent a date

After every result, add this check for the person who approves it:
- Does every task have an owner or NO OWNER?
- Are dates exact?
- Are all decisions present?
```

## The one minute check

1. Does every task have an owner or NO OWNER?
2. Are dates exact?
3. Are all decisions present?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Assign a task to someone who was not named
- Invent a date
