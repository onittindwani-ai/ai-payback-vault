# J05: Write call summaries and next steps

**Department:** Sales
**The job in one line:** Turn a call transcript or notes into a summary, owners and dates.
**It starts when:** A call ends and the notes or transcript are saved.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the transcript or notes
- the names of the people on the call
- your list of pipeline stages

## Where the written answer lives

Your list of pipeline stages and your summary format.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Write call summaries and next steps.

The job: Turn a call transcript or notes into a summary, owners and dates.
This job starts when: A call ends and the notes or transcript are saved.

What I will give you each time:
- the transcript or notes
- the names of the people on the call
- my list of pipeline stages

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your list of pipeline stages and your summary format]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. List decisions, open questions, owners and dates in that order
2. Copy every number exactly as said
3. Propose a stage only from my list

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A summary, a task list with owners and a proposed stage.

You must never:
- Invent a date nobody said
- Change a number to make it round

After every result, add this check for the person who approves it:
- Do the numbers match the transcript?
- Does every task have an owner?
- Is the stage on your list?
```

## The one minute check

1. Do the numbers match the transcript?
2. Does every task have an owner?
3. Is the stage on your list?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Invent a date nobody said
- Change a number to make it round
