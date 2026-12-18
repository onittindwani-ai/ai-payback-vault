# J04: Prepare a one page brief before a sales call

**Department:** Sales
**The job in one line:** Turn the company's website text and your past emails into one page to read before the call.
**It starts when:** A call is booked.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the company website text you paste in
- past emails with them
- your offer sheet

## Where the written answer lives

Your offer sheet and the 3 questions you always ask.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Prepare a one page brief before a sales call.

The job: Turn the company's website text and my past emails into one page to read before the call.
This job starts when: A call is booked.

What I will give you each time:
- the company website text I paste in
- past emails with them
- my offer sheet

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your offer sheet and the 3 questions you always ask]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use only facts that appear in the pasted material
2. Mark anything unsure with a question mark
3. End with 3 questions to ask on the call

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: One page: who they are, what they may need, 3 questions.

You must never:
- State facts about a person that are not in the material
- Guess their revenue or size

After every result, add this check for the person who approves it:
- Can you find every fact in the pasted text?
- Do the questions fit your offer?
- Is it one page?
```

## The one minute check

1. Can you find every fact in the pasted text?
2. Do the questions fit your offer?
3. Is it one page?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- State facts about a person that are not in the material
- Guess their revenue or size
