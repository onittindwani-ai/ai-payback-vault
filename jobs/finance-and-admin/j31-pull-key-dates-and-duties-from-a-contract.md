# J31: Pull key dates and duties from a contract

**Department:** Finance and admin
**The job in one line:** Read a contract and list dates, amounts and duties for a person to confirm. This is not legal advice.
**It starts when:** A contract is signed or renewed.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the contract text
- your list of things to extract

## Where the written answer lives

Your list of things to extract and who reviews contracts.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Pull key dates and duties from a contract.

The job: Read a contract and list dates, amounts and duties for a person to confirm. This is not legal advice.
This job starts when: A contract is signed or renewed.

What I will give you each time:
- the contract text
- my list of things to extract

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your list of things to extract and who reviews contracts]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Quote the sentence behind every item
2. Mark unclear terms UNCLEAR
3. Give dates in one format

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A table of item, quote and page.

You must never:
- Give legal advice
- Say a contract is safe

After every result, add this check for the person who approves it:
- Is every quote real?
- Are dates right?
- Are unclear terms marked?
```

## The one minute check

1. Is every quote real?
2. Are dates right?
3. Are unclear terms marked?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Give legal advice
- Say a contract is safe
