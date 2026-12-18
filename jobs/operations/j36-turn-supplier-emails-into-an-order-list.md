# J36: Turn supplier emails into an order list

**Department:** Operations
**The job in one line:** Read supplier emails and list what is ordered, when and for how much.
**It starts when:** A supplier email arrives.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the email
- your open orders list

## Where the written answer lives

Your open orders list format.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Turn supplier emails into an order list.

The job: Read supplier emails and list what is ordered, when and for how much.
This job starts when: A supplier email arrives.

What I will give you each time:
- the email
- my open orders list

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your open orders list format]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. List item, quantity, price and date
2. Mark anything that differs from the open order
3. Never merge two orders

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: An order table and a list of differences.

You must never:
- Confirm an order
- Change a price

After every result, add this check for the person who approves it:
- Do quantities match the email?
- Are differences real?
- Is each order separate?
```

## The one minute check

1. Do quantities match the email?
2. Are differences real?
3. Is each order separate?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Confirm an order
- Change a price
