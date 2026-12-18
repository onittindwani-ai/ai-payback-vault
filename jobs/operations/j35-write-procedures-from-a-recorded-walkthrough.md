# J35: Write procedures from a recorded walkthrough

**Department:** Operations
**The job in one line:** Turn a transcript of someone doing a task into a step by step procedure.
**It starts when:** Someone records themselves doing a task.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the transcript
- your procedure format
- your tool names list

## Where the written answer lives

Your procedure format and tool names list.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Write procedures from a recorded walkthrough.

The job: Turn a transcript of someone doing a task into a step by step procedure.
This job starts when: Someone records themselves doing a task.

What I will give you each time:
- the transcript
- my procedure format
- my tool names list

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your procedure format and tool names list]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Number every step
2. Use tool names exactly
3. Mark any step the speaker skipped as MISSING

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A numbered procedure with a MISSING list.

You must never:
- Add steps nobody described
- Change a tool name

After every result, add this check for the person who approves it:
- Can a new person follow it?
- Are tool names right?
- Are gaps marked?
```

## The one minute check

1. Can a new person follow it?
2. Are tool names right?
3. Are gaps marked?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Add steps nobody described
- Change a tool name
