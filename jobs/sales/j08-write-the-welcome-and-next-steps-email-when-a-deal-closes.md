# J08: Write the welcome and next steps email when a deal closes

**Department:** Sales
**The job in one line:** Draft the welcome email that tells a new customer exactly what happens next.
**It starts when:** A deal is marked won.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the deal details
- your onboarding steps
- the name of the person who will help them

## Where the written answer lives

Your onboarding steps and the way you welcome customers.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Write the welcome and next steps email when a deal closes.

The job: Draft the welcome email that tells a new customer exactly what happens next.
This job starts when: A deal is marked won.

What I will give you each time:
- the deal details
- my onboarding steps
- the name of the person who will help them

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your onboarding steps and the way you welcome customers]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. List the next 3 steps with dates where I have them
2. Name one person to contact
3. Keep it under 150 words

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A draft welcome email.

You must never:
- Promise anything that is not in the deal
- Send before a person approves

After every result, add this check for the person who approves it:
- Are the steps the ones in your list?
- Is the contact right?
- Are the dates real?
```

## The one minute check

1. Are the steps the ones in your list?
2. Is the contact right?
3. Are the dates real?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Promise anything that is not in the deal
- Send before a person approves
