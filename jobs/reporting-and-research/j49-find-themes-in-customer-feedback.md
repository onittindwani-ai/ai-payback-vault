# J49: Find themes in customer feedback

**Department:** Reporting and research
**The job in one line:** Read reviews or survey answers and list the themes with real quotes.
**It starts when:** You collect new feedback.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the feedback text
- your list of themes

## Where the written answer lives

Your list of themes.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Find themes in customer feedback.

The job: Read reviews or survey answers and list the themes with real quotes.
This job starts when: I collect new feedback.

What I will give you each time:
- the feedback text
- my list of themes

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your list of themes]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Group by my themes first
2. Put unmatched comments in an OTHER list
3. Show a count and one real quote per theme

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A table of theme, count and quote.

You must never:
- Invent a theme without quotes
- Change a quote

After every result, add this check for the person who approves it:
- Do the counts match a quick count?
- Are quotes real?
- Is OTHER separate?
```

## The one minute check

1. Do the counts match a quick count?
2. Are quotes real?
3. Is OTHER separate?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Invent a theme without quotes
- Change a quote
