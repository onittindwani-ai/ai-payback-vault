# J27: Sort expense receipts into your categories

**Department:** Finance and admin
**The job in one line:** Read receipts and label each with your category and the amount.
**It starts when:** New receipts are uploaded.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the receipt text or photos
- your category list
- your rules for what is not allowed

## Where the written answer lives

Your category list and your not allowed rules.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Sort expense receipts into my categories.

The job: Read receipts and label each with my category and the amount.
This job starts when: New receipts are uploaded.

What I will give you each time:
- the receipt text or photos
- my category list
- my rules for what is not allowed

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your category list and your not allowed rules]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use only my categories
2. Copy the amount and date exactly
3. Mark unreadable receipts UNREADABLE

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A table of date, supplier, amount, category and flag.

You must never:
- Guess a missing amount
- Approve an expense

After every result, add this check for the person who approves it:
- Do 5 random amounts match the receipts?
- Are all categories yours?
- Are unreadable ones flagged?
```

## The one minute check

1. Do 5 random amounts match the receipts?
2. Are all categories yours?
3. Are unreadable ones flagged?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Guess a missing amount
- Approve an expense
