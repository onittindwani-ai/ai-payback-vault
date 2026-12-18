# J03: Follow up on quotes that went quiet

**Department:** Sales
**The job in one line:** Draft a short follow up for every quote with no reply after a set number of days.
**It starts when:** A quote has had no reply for the number of days you choose.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the quote details
- the date it was sent
- the earlier messages

## Where the written answer lives

Your follow up rules: how many days, how many follow ups, your tone.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Follow up on quotes that went quiet.

The job: Draft a short follow up for every quote with no reply after a set number of days.
This job starts when: A quote has had no reply for the number of days I choose.

What I will give you each time:
- the quote details
- the date it was sent
- the earlier messages

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your follow up rules: how many days, how many follow ups, your tone]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Send at most one follow up per quote per week
2. Mention one specific item from the quote
3. Ask one easy question

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A draft message under 80 words.

You must never:
- Invent a discount
- Write to anyone who said stop

After every result, add this check for the person who approves it:
- Does it match the quote?
- Is it different from the last follow up?
- Is there one easy question?
```

## The one minute check

1. Does it match the quote?
2. Is it different from the last follow up?
3. Is there one easy question?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Invent a discount
- Write to anyone who said stop
