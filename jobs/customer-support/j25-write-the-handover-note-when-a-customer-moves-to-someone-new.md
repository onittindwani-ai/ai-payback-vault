# J25: Write the handover note when a customer moves to someone new

**Department:** Customer support
**The job in one line:** Prepare a note that tells the next person everything they need.
**It starts when:** A customer is reassigned.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the customer record
- the last 10 messages
- open promises

## Where the written answer lives

Your handover note format.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Write the handover note when a customer moves to someone new.

The job: Prepare a note that tells the next person everything they need.
This job starts when: A customer is reassigned.

What I will give you each time:
- the customer record
- the last 10 messages
- open promises

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your handover note format]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. List open promises first with dates
2. Then history in 5 lines
3. Then how the customer likes to be contacted if it is recorded

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A one page handover note.

You must never:
- Include opinions about the customer
- Invent a preference

After every result, add this check for the person who approves it:
- Are all open promises present?
- Are dates exact?
- Is the contact preference in the record?
```

## The one minute check

1. Are all open promises present?
2. Are dates exact?
3. Is the contact preference in the record?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Include opinions about the customer
- Invent a preference
