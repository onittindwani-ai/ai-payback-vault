# J40: List what to reorder from stock counts

**Department:** Operations
**The job in one line:** Compare stock counts with your minimum levels and list what to reorder.
**It starts when:** After a stock count.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the stock count
- your minimum levels
- your supplier list

## Where the written answer lives

Your minimum levels and reorder quantities.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: List what to reorder from stock counts.

The job: Compare stock counts with my minimum levels and list what to reorder.
This job starts when: After a stock count.

What I will give you each time:
- the stock count
- my minimum levels
- my supplier list

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your minimum levels and reorder quantities]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. List items at or below the minimum
2. Use my reorder quantity
3. Group by supplier

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A reorder list per supplier.

You must never:
- Place an order
- Change a minimum level

After every result, add this check for the person who approves it:
- Is each item really below the minimum?
- Are quantities yours?
- Are suppliers right?
```

## The one minute check

1. Is each item really below the minimum?
2. Are quantities yours?
3. Are suppliers right?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Place an order
- Change a minimum level
