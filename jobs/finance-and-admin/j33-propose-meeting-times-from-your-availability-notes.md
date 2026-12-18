# J33: Propose meeting times from your availability notes

**Department:** Finance and admin
**The job in one line:** Suggest three times for a meeting using the availability you wrote down.
**It starts when:** Someone asks to book a meeting.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the request
- your availability notes
- your meeting length rules

## Where the written answer lives

Your availability notes and meeting length rules.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Propose meeting times from my availability notes.

The job: Suggest three times for a meeting using the availability I wrote down.
This job starts when: Someone asks to book a meeting.

What I will give you each time:
- the request
- my availability notes
- my meeting length rules

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your availability notes and meeting length rules]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Offer 3 options inside my availability
2. Respect my buffer rule
3. Include the time zone

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A draft reply with 3 time options.

You must never:
- Book anything
- Offer a time outside my notes

After every result, add this check for the person who approves it:
- Are all times inside your availability?
- Is the time zone right?
- Is the buffer kept?
```

## The one minute check

1. Are all times inside your availability?
2. Is the time zone right?
3. Is the buffer kept?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Book anything
- Offer a time outside your notes
