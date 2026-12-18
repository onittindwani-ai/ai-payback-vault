# J42: Turn rough notes into a clean incident report

**Department:** Operations
**The job in one line:** Write a plain incident report from the notes taken at the time.
**It starts when:** An incident happens and notes exist.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the rough notes
- your incident report format

## Where the written answer lives

Your incident report format.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Turn rough notes into a clean incident report.

The job: Write a plain incident report from the notes taken at the time.
This job starts when: An incident happens and notes exist.

What I will give you each time:
- the rough notes
- my incident report format

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your incident report format]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Put events in time order
2. Quote times and names exactly as in the notes
3. Mark gaps as NOT RECORDED

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A clean report with a NOT RECORDED list.

You must never:
- Add causes nobody noted
- Assign blame

After every result, add this check for the person who approves it:
- Is the order right?
- Are times exact?
- Are gaps marked?
```

## The one minute check

1. Is the order right?
2. Are times exact?
3. Are gaps marked?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Add causes nobody noted
- Assign blame
