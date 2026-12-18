# J37: Check delivery confirmations against orders

**Department:** Operations
**The job in one line:** Compare what arrived with what you ordered and list what is missing.
**It starts when:** A delivery arrives.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the delivery note
- the order
- your tolerance rules

## Where the written answer lives

Your tolerance rules for short or damaged deliveries.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Check delivery confirmations against orders.

The job: Compare what arrived with what I ordered and list what is missing.
This job starts when: A delivery arrives.

What I will give you each time:
- the delivery note
- the order
- my tolerance rules

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your tolerance rules for short or damaged deliveries]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Compare item and quantity
2. List missing and extra items
3. Mark damaged items from the notes only

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A table of item, ordered, received and status.

You must never:
- Accept a delivery
- Contact the supplier

After every result, add this check for the person who approves it:
- Do counts match?
- Are missing items real?
- Are damaged items from the notes?
```

## The one minute check

1. Do counts match?
2. Are missing items real?
3. Are damaged items from the notes?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Accept a delivery
- Contact the supplier
