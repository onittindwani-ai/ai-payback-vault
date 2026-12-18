# J41: Draft quotes for repeat jobs from past quotes

**Department:** Operations
**The job in one line:** Build a first quote for a job like one you have done before.
**It starts when:** A request comes in for a familiar type of job.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the request
- 3 similar past quotes
- your price list

## Where the written answer lives

Your price list and your quote template.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Draft quotes for repeat jobs from past quotes.

The job: Build a first quote for a job like one I have done before.
This job starts when: A request comes in for a familiar type of job.

What I will give you each time:
- the request
- 3 similar past quotes
- my price list

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your price list and your quote template]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use the closest past quote as the base
2. Take prices from the current price list
3. List every difference from the past job

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A draft quote and a list of differences.

You must never:
- Reuse an old price
- Send the quote

After every result, add this check for the person who approves it:
- Are prices current?
- Are differences listed?
- Is the template followed?
```

## The one minute check

1. Are prices current?
2. Are differences listed?
3. Is the template followed?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Reuse an old price
- Send the quote
