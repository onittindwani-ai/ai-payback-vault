# J45: Draft interview questions for a role

**Department:** Hiring and people
**The job in one line:** Write the same structured questions for every candidate for one role.
**It starts when:** You schedule interviews.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the job description
- your scoring scale

## Where the written answer lives

Your scoring scale.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Draft interview questions for a role.

The job: Write the same structured questions for every candidate for one role.
This job starts when: I schedule interviews.

What I will give you each time:
- the job description
- my scoring scale

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your scoring scale]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Ask about the duties in the job description
2. Give each question a 1 to 5 scoring guide
3. Use the same questions for every candidate

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: 8 questions with scoring guides.

You must never:
- Ask about family, age, health or other protected topics
- Rank people

After every result, add this check for the person who approves it:
- Does each question match a duty?
- Does each have a scoring guide?
- Are they legal to ask where you operate?
```

## The one minute check

1. Does each question match a duty?
2. Does each have a scoring guide?
3. Are they legal to ask where you operate?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Ask about family, age, health or other protected topics
- Rank people
