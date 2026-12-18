# J44: Write a job post from a role brief

**Department:** Hiring and people
**The job in one line:** Turn your notes about a role into a clear job post.
**It starts when:** You open a role.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the role brief
- your company description
- your job post format

## Where the written answer lives

Your job post format and company description.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Write a job post from a role brief.

The job: Turn my notes about a role into a clear job post.
This job starts when: I open a role.

What I will give you each time:
- the role brief
- my company description
- my job post format

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your job post format and company description]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use only duties and requirements in the brief
2. Put pay in only if the brief states it
3. Avoid words in my banned list

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A job post draft.

You must never:
- Add benefits I did not list
- Add requirements that exclude people without reason

After every result, add this check for the person who approves it:
- Are all duties from the brief?
- Is pay only if stated?
- Are banned words absent?
```

## The one minute check

1. Are all duties from the brief?
2. Is pay only if stated?
3. Are banned words absent?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Add benefits you did not list
- Add requirements that exclude people without reason
