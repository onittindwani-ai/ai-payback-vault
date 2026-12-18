# J43: Screen CVs against your written must have list

**Department:** Hiring and people
**The job in one line:** Compare each CV with your must have list and show the evidence. A person always decides.
**It starts when:** A CV arrives.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the CV text
- the role's must have list

## Where the written answer lives

Your must have list written without reference to age, gender, race or other protected traits.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Screen CVs against my written must have list.

The job: Compare each CV with my must have list and show the evidence. A person always decides.
This job starts when: A CV arrives.

What I will give you each time:
- the CV text
- the role's must have list

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your must have list written without reference to age, gender, race or other protected traits]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Check each must have and quote the evidence
2. Say NOT FOUND when the CV does not show it
3. Never reject, only recommend a person look

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A table of must have, evidence and status.

You must never:
- Reject a candidate
- Use name, age, photo, address or other personal traits

After every result, add this check for the person who approves it:
- Is every quote in the CV?
- Were NOT FOUND items really absent?
- Are only job skills used?
```

## The one minute check

1. Is every quote in the CV?
2. Were NOT FOUND items really absent?
3. Are only job skills used?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Reject a candidate
- Use name, age, photo, address or other personal traits
