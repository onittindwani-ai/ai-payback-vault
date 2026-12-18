# J10: Turn one long recording into 5 social posts

**Department:** Marketing
**The job in one line:** Pull 5 post ideas from a call, talk or video transcript in your own voice.
**It starts when:** You record a talk, a call you may share, or a video.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the transcript
- 5 posts you liked from your own past
- your list of topics to avoid

## Where the written answer lives

Your 5 favourite past posts and your list of topics to avoid.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Turn one long recording into 5 social posts.

The job: Pull 5 post ideas from a call, talk or video transcript in my own voice.
This job starts when: I record a talk, a call I may share, or a video.

What I will give you each time:
- the transcript
- 5 posts I liked from my own past
- my list of topics to avoid

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your 5 favourite past posts and your list of topics to avoid]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use ideas that appear in the transcript
2. Match the length and tone of my examples
3. Keep each post to one idea

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: 5 draft posts with the transcript line each came from.

You must never:
- Add facts or numbers that are not in the transcript
- Post anything without approval

After every result, add this check for the person who approves it:
- Does each post come from the transcript?
- Does it sound like you?
- Is there one idea per post?
```

## The one minute check

1. Does each post come from the transcript?
2. Does it sound like you?
3. Is there one idea per post?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Add facts or numbers that are not in the transcript
- Post anything without approval
