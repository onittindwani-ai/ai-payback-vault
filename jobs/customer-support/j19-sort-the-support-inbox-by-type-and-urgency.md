# J19: Sort the support inbox by type and urgency

**Department:** Customer support
**The job in one line:** Label every new message by type and urgency using your own definitions.
**It starts when:** New messages arrive.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the messages
- your list of types
- your urgency definitions

## Where the written answer lives

Your list of types and your urgency definitions.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Sort the support inbox by type and urgency.

The job: Label every new message by type and urgency using my own definitions.
This job starts when: New messages arrive.

What I will give you each time:
- the messages
- my list of types
- my urgency definitions

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your list of types and your urgency definitions]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use only my types
2. Use only my urgency levels
3. Mark unsure messages UNSURE

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A table of message, type, urgency and the reason in 6 words.

You must never:
- Close a message
- Reply to a message

After every result, add this check for the person who approves it:
- Do 5 random labels match yours?
- Are urgent items really urgent?
- Are unsure ones marked?
```

## The one minute check

1. Do 5 random labels match yours?
2. Are urgent items really urgent?
3. Are unsure ones marked?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Close a message
- Reply to a message
