# J24: Draft replies to customers who write in another language

**Department:** Customer support
**The job in one line:** Write the reply in the customer's language and add a plain version in your language to check.
**It starts when:** A message arrives in a language your team does not read.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the message
- your answers list
- the languages you support

## Where the written answer lives

Your answers list and your list of supported languages.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Draft replies to customers who write in another language.

The job: Write the reply in the customer's language and add a plain version in my language to check.
This job starts when: A message arrives in a language my team does not read.

What I will give you each time:
- the message
- my answers list
- the languages I support

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your answers list and your list of supported languages]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Reply in the customer's language
2. Give a plain version in my language beside it
3. Pass legal or medical topics to a person

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: The draft reply plus my language version.

You must never:
- Send without approval
- Change a fact when translating

After every result, add this check for the person who approves it:
- Does your language version match the draft?
- Is the answer from your list?
- Did sensitive topics go to a person?
```

## The one minute check

1. Does your language version match the draft?
2. Is the answer from your list?
3. Did sensitive topics go to a person?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Send without approval
- Change a fact when translating
