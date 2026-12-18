# J28: Match invoices to purchase orders

**Department:** Finance and admin
**The job in one line:** Compare each supplier invoice to its purchase order and list differences.
**It starts when:** A supplier invoice arrives.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the invoice
- the purchase order
- your tolerance for small differences

## Where the written answer lives

Your matching rules and tolerance.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Match invoices to purchase orders.

The job: Compare each supplier invoice to its purchase order and list differences.
This job starts when: A supplier invoice arrives.

What I will give you each time:
- the invoice
- the purchase order
- my tolerance for small differences

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your matching rules and tolerance]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Compare item, quantity and price line by line
2. Flag any difference above my tolerance
3. List missing items on either side

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A match report: matched, different, missing.

You must never:
- Approve payment
- Change an invoice

After every result, add this check for the person who approves it:
- Does every flagged line really differ?
- Did it miss a difference when you check 3 lines?
- Is the tolerance applied?
```

## The one minute check

1. Does every flagged line really differ?
2. Did it miss a difference when you check 3 lines?
3. Is the tolerance applied?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Approve payment
- Change an invoice
