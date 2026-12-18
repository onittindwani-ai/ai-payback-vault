# J20: Shorten a long email thread to 5 lines

**Department:** Customer support
**The job in one line:** Summarise a thread so a new person can pick it up in 30 seconds.
**It starts when:** A thread is handed to someone new.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the full thread
- the customer record

## Where the written answer lives

Your 5 line summary format.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Shorten a long email thread to 5 lines.

The job: Summarise a thread so a new person can pick it up in 30 seconds.
This job starts when: A thread is handed to someone new.

What I will give you each time:
- the full thread
- the customer record

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your 5 line summary format]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. State the problem, what was tried, what was promised, what is open and who owns it
2. Keep dates and amounts exactly
3. Quote promises in the customer's words

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A 5 line summary.

You must never:
- Add opinions
- Drop a promise

After every result, add this check for the person who approves it:
- Are dates and amounts exact?
- Are all promises included?
- Does the owner exist?
```

## The one minute check

1. Are dates and amounts exact?
2. Are all promises included?
3. Does the owner exist?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Add opinions
- Drop a promise
