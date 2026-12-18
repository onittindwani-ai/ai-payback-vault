# J48: Write a monthly note on competitor pages you paste in

**Department:** Reporting and research
**The job in one line:** Compare competitor pages you paste in with last month's copies and list what changed.
**It starts when:** Once a month.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- this month's pasted pages
- last month's pasted pages
- the list of things you watch

## Where the written answer lives

Your list of things you watch, such as prices and offers.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Write a monthly note on competitor pages I paste in.

The job: Compare competitor pages I paste in with last month's copies and list what changed.
This job starts when: Once a month.

What I will give you each time:
- this month's pasted pages
- last month's pasted pages
- the list of things I watch

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your list of things you watch, such as prices and offers]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Report only changes in the things I watch
2. Quote the old and new text
3. Say NO CHANGE when nothing changed

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A table of competitor, old text, new text.

You must never:
- Guess what a competitor plans
- Use a page I did not paste

After every result, add this check for the person who approves it:
- Are quotes exact?
- Did it miss a change you can see?
- Are unchanged pages marked?
```

## The one minute check

1. Are quotes exact?
2. Did it miss a change you can see?
3. Are unchanged pages marked?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Guess what a competitor plans
- Use a page you did not paste
