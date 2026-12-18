# J39: Check finished work against your checklist

**Department:** Operations
**The job in one line:** Compare photos or notes from a finished job with your quality checklist.
**It starts when:** A job is marked finished.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the photos or notes
- your quality checklist

## Where the written answer lives

Your quality checklist.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Check finished work against my checklist.

The job: Compare photos or notes from a finished job with my quality checklist.
This job starts when: A job is marked finished.

What I will give you each time:
- the photos or notes
- my quality checklist

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your quality checklist]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Go through the checklist line by line
2. Mark each line PASS, FAIL or CANNOT SEE
3. Only use what the photos or notes show

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A checklist with PASS, FAIL or CANNOT SEE per line.

You must never:
- Pass a line without evidence
- Sign off the job

After every result, add this check for the person who approves it:
- Does every PASS have evidence?
- Are CANNOT SEE lines honest?
- Is the list complete?
```

## The one minute check

1. Does every PASS have evidence?
2. Are CANNOT SEE lines honest?
3. Is the list complete?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Pass a line without evidence
- Sign off the job
