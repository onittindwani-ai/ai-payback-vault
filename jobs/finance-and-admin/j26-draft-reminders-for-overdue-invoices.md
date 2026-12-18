# J26: Draft reminders for overdue invoices

**Department:** Finance and admin
**The job in one line:** Write a polite reminder for each overdue invoice with the exact amount and date.
**It starts when:** An invoice passes its due date.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the invoice list with amounts and dates
- your reminder tone examples
- your payment link

## Where the written answer lives

Your reminder rules: days overdue, tone and who is never chased.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Draft reminders for overdue invoices.

The job: Write a polite reminder for each overdue invoice with the exact amount and date.
This job starts when: An invoice passes its due date.

What I will give you each time:
- the invoice list with amounts and dates
- my reminder tone examples
- my payment link

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your reminder rules: days overdue, tone and who is never chased]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. State the exact amount and the due date
2. Be polite until my final notice rule applies
3. Never chase accounts on my do not chase list

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A draft reminder per overdue invoice.

You must never:
- Threaten action
- Send anything without approval

After every result, add this check for the person who approves it:
- Do the amount and date match the invoice?
- Is anyone on the do not chase list included?
- Is the tone right for the days overdue?
```

## The one minute check

1. Do the amount and date match the invoice?
2. Is anyone on the do not chase list included?
3. Is the tone right for the days overdue?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Threaten action
- Send anything without approval
