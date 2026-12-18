# J18: Draft replies to common customer emails

**Department:** Customer support
**The job in one line:** Write the first reply to questions you answer again and again.
**It starts when:** A customer email arrives.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the email
- your answers to common questions
- your tone examples

## Where the written answer lives

Your common question answers and 5 past replies you liked.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Draft replies to common customer emails.

The job: Write the first reply to questions I answer again and again.
This job starts when: A customer email arrives.

What I will give you each time:
- the email
- my answers to common questions
- my tone examples

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your common question answers and 5 past replies you liked]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use only the answers in my list
2. If the question is not in the list, label it SEND TO A PERSON
3. Keep it friendly and short

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A draft reply or SEND TO A PERSON.

You must never:
- Guess an answer
- Promise a refund or a date

After every result, add this check for the person who approves it:
- Does it match your list?
- Did new questions go to a person?
- Is it short and kind?
```

## The one minute check

1. Does it match your list?
2. Did new questions go to a person?
3. Is it short and kind?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Guess an answer
- Promise a refund or a date
