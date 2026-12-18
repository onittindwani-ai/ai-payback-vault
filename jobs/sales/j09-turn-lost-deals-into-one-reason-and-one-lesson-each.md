# J09: Turn lost deals into one reason and one lesson each

**Department:** Sales
**The job in one line:** Read your notes on lost deals and give one clear reason and one lesson per deal.
**It starts when:** A deal is marked lost, or once a month for all lost deals.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the notes on each lost deal
- your list of loss reasons

## Where the written answer lives

Your list of loss reasons.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Turn lost deals into one reason and one lesson each.

The job: Read my notes on lost deals and give one clear reason and one lesson per deal.
This job starts when: A deal is marked lost, or once a month for all lost deals.

What I will give you each time:
- the notes on each lost deal
- my list of loss reasons

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your list of loss reasons]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Choose the reason only from my list
2. Quote the line in the notes that supports it
3. Mark deals with no clear reason as unknown

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A table of deal, reason, supporting line and one lesson.

You must never:
- Blame a person
- Invent a reason when the notes are silent

After every result, add this check for the person who approves it:
- Is every reason on your list?
- Does every row quote the notes?
- Are unknown deals marked unknown?
```

## The one minute check

1. Is every reason on your list?
2. Does every row quote the notes?
3. Are unknown deals marked unknown?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Blame a person
- Invent a reason when the notes are silent
