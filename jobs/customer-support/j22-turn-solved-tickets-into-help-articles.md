# J22: Turn solved tickets into help articles

**Department:** Customer support
**The job in one line:** Convert a solved ticket into a short help article for your site.
**It starts when:** A ticket is marked solved and tagged as useful.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the ticket thread
- your article format
- your product names list

## Where the written answer lives

Your article format and product names list.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Turn solved tickets into help articles.

The job: Convert a solved ticket into a short help article for my site.
This job starts when: A ticket is marked solved and tagged as useful.

What I will give you each time:
- the ticket thread
- my article format
- my product names list

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your article format and product names list]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Remove names and private details
2. Write the steps in the order that fixed it
3. Use my product names exactly

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A help article draft with title and steps.

You must never:
- Include a customer's name or order number
- Add steps that were not in the ticket

After every result, add this check for the person who approves it:
- Are private details gone?
- Do the steps work in order?
- Are product names right?
```

## The one minute check

1. Are private details gone?
2. Do the steps work in order?
3. Are product names right?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Include a customer's name or order number
- Add steps that were not in the ticket
