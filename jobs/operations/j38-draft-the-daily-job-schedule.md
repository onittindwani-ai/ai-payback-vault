# J38: Draft the daily job schedule

**Department:** Operations
**The job in one line:** Build a first draft of tomorrow's schedule from the jobs and who is available.
**It starts when:** The end of each working day.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- tomorrow's jobs
- staff availability
- your scheduling rules

## Where the written answer lives

Your scheduling rules: skills, travel time, breaks.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Draft the daily job schedule.

The job: Build a first draft of tomorrow's schedule from the jobs and who is available.
This job starts when: The end of each working day.

What I will give you each time:
- tomorrow's jobs
- staff availability
- my scheduling rules

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your scheduling rules: skills, travel time, breaks]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Match each job to a person with the right skill
2. Keep travel time between jobs
3. Flag any job that does not fit

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A schedule table plus a list of jobs that do not fit.

You must never:
- Send the schedule to staff
- Break a rule to make it fit

After every result, add this check for the person who approves it:
- Does each person have the skill?
- Is travel time kept?
- Are unfitting jobs flagged?
```

## The one minute check

1. Does each person have the skill?
2. Is travel time kept?
3. Are unfitting jobs flagged?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Send the schedule to staff
- Break a rule to make it fit
