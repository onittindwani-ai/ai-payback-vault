# J46: Write the first week plan email for a new hire

**Department:** Hiring and people
**The job in one line:** Send a new person a clear plan for their first week.
**It starts when:** A new hire accepts the offer.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the start date
- your onboarding checklist
- the manager's name

## Where the written answer lives

Your onboarding checklist.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Write the first week plan email for a new hire.

The job: Send a new person a clear plan for their first week.
This job starts when: A new hire accepts the offer.

What I will give you each time:
- the start date
- my onboarding checklist
- the manager's name

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your onboarding checklist]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. List day by day
2. Name who they meet and when
3. Include what to bring

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A draft email.

You must never:
- Share pay or private details
- Send before a person approves

After every result, add this check for the person who approves it:
- Are all days from your checklist?
- Are names right?
- Is the start date correct?
```

## The one minute check

1. Are all days from your checklist?
2. Are names right?
3. Is the start date correct?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Share pay or private details
- Send before a person approves
