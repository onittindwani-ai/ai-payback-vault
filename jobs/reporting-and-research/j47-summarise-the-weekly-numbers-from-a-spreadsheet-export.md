# J47: Summarise the weekly numbers from a spreadsheet export

**Department:** Reporting and research
**The job in one line:** Turn your weekly export into 5 lines a busy person can read.
**It starts when:** End of each week.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the export
- last week's numbers
- the 5 numbers you care about

## Where the written answer lives

Your 5 numbers and how you define each.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Summarise the weekly numbers from a spreadsheet export.

The job: Turn my weekly export into 5 lines a busy person can read.
This job starts when: End of each week.

What I will give you each time:
- the export
- last week's numbers
- the 5 numbers I care about

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your 5 numbers and how you define each]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Report only my 5 numbers
2. Show change against last week
3. Copy every figure exactly

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: 5 lines with number, change and one plain note.

You must never:
- Explain why a number moved without evidence
- Round figures

After every result, add this check for the person who approves it:
- Do figures match the export?
- Is the change right?
- Are only your 5 numbers used?
```

## The one minute check

1. Do figures match the export?
2. Is the change right?
3. Are only your 5 numbers used?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Explain why a number moved without evidence
- Round figures
