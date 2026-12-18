# J16: Check your content against your own claim rules

**Department:** Marketing
**The job in one line:** Read a draft and flag every claim that needs a source or approval.
**It starts when:** A draft is ready to publish.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the draft
- your claim rules
- your list of approved sources

## Where the written answer lives

Your claim rules and your list of approved sources.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Check my content against my own claim rules.

The job: Read a draft and flag every claim that needs a source or approval.
This job starts when: A draft is ready to publish.

What I will give you each time:
- the draft
- my claim rules
- my list of approved sources

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your claim rules and your list of approved sources]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Flag every number, comparison and guarantee
2. Match each flagged claim to an approved source or mark it unsourced
3. Do not rewrite the draft

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A list of flagged claims with source or UNSOURCED.

You must never:
- Approve a claim yourself
- Make up a source

After every result, add this check for the person who approves it:
- Did it catch every number?
- Are matched sources really approved?
- Did it leave the draft alone?
```

## The one minute check

1. Did it catch every number?
2. Are matched sources really approved?
3. Did it leave the draft alone?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Approve a claim yourself
- Make up a source
