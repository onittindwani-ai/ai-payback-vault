# J14: Turn a case study into a one page summary

**Department:** Marketing
**The job in one line:** Shorten a customer story into one page you can send to prospects.
**It starts when:** A case study is approved for sharing.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the full case study
- the customer's approval note
- your one page format

## Where the written answer lives

Your one page format and the customer's approval note.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Turn a case study into a one page summary.

The job: Shorten a customer story into one page I can send to prospects.
This job starts when: A case study is approved for sharing.

What I will give you each time:
- the full case study
- the customer's approval note
- my one page format

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your one page format and the customer's approval note]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Keep every number exactly as written
2. Use the customer's own words in quotes only if they are in the original
3. Follow my one page format

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A one page summary and a list of every number used.

You must never:
- Name a customer without approval
- Round or improve a result

After every result, add this check for the person who approves it:
- Do all numbers match the original?
- Are quotes real?
- Does it follow the format?
```

## The one minute check

1. Do all numbers match the original?
2. Are quotes real?
3. Does it follow the format?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Name a customer without approval
- Round or improve a result
