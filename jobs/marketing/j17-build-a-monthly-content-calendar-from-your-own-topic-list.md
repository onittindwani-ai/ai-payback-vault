# J17: Build a monthly content calendar from your own topic list

**Department:** Marketing
**The job in one line:** Lay out a month of posts using the topics and dates you already have.
**It starts when:** The last week of each month.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- your topic list
- your key dates for the month
- how often you post

## Where the written answer lives

Your topic list and posting rhythm.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Build a monthly content calendar from my own topic list.

The job: Lay out a month of posts using the topics and dates I already have.
This job starts when: The last week of each month.

What I will give you each time:
- my topic list
- my key dates for the month
- how often I post

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your topic list and posting rhythm]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use only topics from my list
2. Place key dates first
3. Do not repeat a topic inside 7 days

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A calendar table of date, channel and topic.

You must never:
- Add topics I did not list
- Schedule anything live

After every result, add this check for the person who approves it:
- Are all topics yours?
- Are key dates placed?
- Is the rhythm right?
```

## The one minute check

1. Are all topics yours?
2. Are key dates placed?
3. Is the rhythm right?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Add topics you did not list
- Schedule anything live
