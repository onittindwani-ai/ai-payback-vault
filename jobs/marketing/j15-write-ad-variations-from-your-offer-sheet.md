# J15: Write ad variations from your offer sheet

**Department:** Marketing
**The job in one line:** Create five versions of an ad from the same offer so you can test them.
**It starts when:** You plan a new ad.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the offer sheet
- the ad rules of the platform
- your best past ad

## Where the written answer lives

Your offer sheet, your best past ad and the platform's ad rules.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Write ad variations from my offer sheet.

The job: Create five versions of an ad from the same offer so I can test them.
This job starts when: I plan a new ad.

What I will give you each time:
- the offer sheet
- the ad rules of the platform
- my best past ad

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your offer sheet, your best past ad and the platform's ad rules]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use only claims in the offer sheet
2. Change the angle, not the offer
3. Stay inside the platform's length limits

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: 5 ad versions each with a one line note on the angle.

You must never:
- Promise a result I cannot prove
- Use a competitor's name

After every result, add this check for the person who approves it:
- Are all claims in the offer sheet?
- Are the angles different?
- Are they inside the limits?
```

## The one minute check

1. Are all claims in the offer sheet?
2. Are the angles different?
3. Are they inside the limits?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Promise a result you cannot prove
- Use a competitor's name
