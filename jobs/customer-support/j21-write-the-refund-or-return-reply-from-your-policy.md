# J21: Write the refund or return reply from your policy

**Department:** Customer support
**The job in one line:** Draft the reply that applies your refund policy to one request.
**It starts when:** A refund or return request arrives.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the request
- the order record
- your refund policy

## Where the written answer lives

Your refund policy.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Write the refund or return reply from my policy.

The job: Draft the reply that applies my refund policy to one request.
This job starts when: A refund or return request arrives.

What I will give you each time:
- the request
- the order record
- my refund policy

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your refund policy]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Quote the policy sentence I applied
2. If the request is outside the policy, label it SEND TO A PERSON
3. Use the order dates exactly

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A draft reply and the policy sentence used.

You must never:
- Grant an exception
- Mention a refund that is not in the policy

After every result, add this check for the person who approves it:
- Is the policy sentence real?
- Do the dates match the order?
- Did edge cases go to a person?
```

## The one minute check

1. Is the policy sentence real?
2. Do the dates match the order?
3. Did edge cases go to a person?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Grant an exception
- Mention a refund that is not in the policy
