# J13: Write product or service descriptions from specs

**Department:** Marketing
**The job in one line:** Turn a spec sheet into clear descriptions for your website or shop.
**It starts when:** A new product or service is added.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the spec sheet
- 3 descriptions you like
- the length you want

## Where the written answer lives

Your 3 favourite descriptions and your list of banned words.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Write product or service descriptions from specs.

The job: Turn a spec sheet into clear descriptions for my website or shop.
This job starts when: A new product or service is added.

What I will give you each time:
- the spec sheet
- 3 descriptions I like
- the length I want

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your 3 favourite descriptions and your list of banned words]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use only facts from the spec sheet
2. Lead with what the customer gets
3. Stay inside the length

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A description plus a list of facts used.

You must never:
- Add features that are not in the spec
- Make health or legal claims

After every result, add this check for the person who approves it:
- Is every fact in the spec sheet?
- Are banned words avoided?
- Is it the right length?
```

## The one minute check

1. Is every fact in the spec sheet?
2. Are banned words avoided?
3. Is it the right length?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Add features that are not in the spec
- Make health or legal claims
