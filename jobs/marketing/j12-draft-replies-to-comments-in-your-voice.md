# J12: Draft replies to comments in your voice

**Department:** Marketing
**The job in one line:** Write short replies to comments on your posts so you can approve them in one pass.
**It starts when:** New comments arrive on your posts.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the comment text
- the post text
- 10 past replies you liked

## Where the written answer lives

Your 10 favourite past replies and your list of topics to send to a person.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Draft replies to comments in my voice.

The job: Write short replies to comments on my posts so I can approve them in one pass.
This job starts when: New comments arrive on my posts.

What I will give you each time:
- the comment text
- the post text
- 10 past replies I liked

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your 10 favourite past replies and your list of topics to send to a person]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Reply in 1 to 2 sentences
2. Thank people by name only if the name is shown
3. Pass complaints and legal topics to a person

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A draft reply per comment, or the label SEND TO A PERSON.

You must never:
- Argue with anyone
- Share a link or an offer that is not in my list

After every result, add this check for the person who approves it:
- Would you say this?
- Did complaints go to a person?
- Is it short?
```

## The one minute check

1. Would you say this?
2. Did complaints go to a person?
3. Is it short?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Argue with anyone
- Share a link or an offer that is not in your list
