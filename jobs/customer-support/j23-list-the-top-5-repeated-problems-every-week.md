# J23: List the top 5 repeated problems every week

**Department:** Customer support
**The job in one line:** Read the week's tickets and list the five problems that came up most.
**It starts when:** End of each week.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the week's tickets
- your list of problem types

## Where the written answer lives

Your list of problem types.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: List the top 5 repeated problems every week.

The job: Read the week's tickets and list the five problems that came up most.
This job starts when: End of each week.

What I will give you each time:
- the week's tickets
- my list of problem types

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your list of problem types]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Count by problem type from my list
2. Show the count next to each
3. Quote one real example per problem

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A top 5 list with counts and examples.

You must never:
- Round counts
- Invent an example

After every result, add this check for the person who approves it:
- Do the counts match a quick manual count?
- Are examples real?
- Are the types yours?
```

## The one minute check

1. Do the counts match a quick manual count?
2. Are examples real?
3. Are the types yours?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Round counts
- Invent an example
