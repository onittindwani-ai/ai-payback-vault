# J29: Summarise monthly spend by supplier

**Department:** Finance and admin
**The job in one line:** Turn a bank or accounting export into a spend by supplier table.
**It starts when:** The last working day of each month.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the transaction export
- your supplier name list
- the last month's table

## Where the written answer lives

Your supplier name list and last month's table.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Summarise monthly spend by supplier.

The job: Turn a bank or accounting export into a spend by supplier table.
This job starts when: The last working day of each month.

What I will give you each time:
- the transaction export
- my supplier name list
- the last month's table

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your supplier name list and last month's table]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Group transactions by supplier from my list
2. Put unknown names in a separate list
3. Compare each total to last month

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A table of supplier, total, change and a list of unknown names.

You must never:
- Merge suppliers I did not list
- Round totals

After every result, add this check for the person who approves it:
- Does the grand total match the export?
- Are unknown names separate?
- Are changes correct?
```

## The one minute check

1. Does the grand total match the export?
2. Are unknown names separate?
3. Are changes correct?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Merge suppliers you did not list
- Round totals
