# J11: Draft the weekly email newsletter from your own notes

**Department:** Marketing
**The job in one line:** Turn your week's notes into a draft newsletter in your usual format.
**It starts when:** Your weekly newsletter day.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- your notes from the week
- the last 3 newsletters
- your list of links

## Where the written answer lives

Your last 3 newsletters and your standard sections.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Draft the weekly email newsletter from my own notes.

The job: Turn my week's notes into a draft newsletter in my usual format.
This job starts when: My weekly newsletter day.

What I will give you each time:
- my notes from the week
- the last 3 newsletters
- my list of links

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your last 3 newsletters and your standard sections]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use my standard sections in order
2. Use only the notes and links provided
3. Keep the subject line under 50 characters

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A full draft with 3 subject line options.

You must never:
- Invent news
- Add a link that I did not provide

After every result, add this check for the person who approves it:
- Are all facts from your notes?
- Do all links come from your list?
- Are the sections in order?
```

## The one minute check

1. Are all facts from your notes?
2. Do all links come from your list?
3. Are the sections in order?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Invent news
- Add a link that you did not provide
