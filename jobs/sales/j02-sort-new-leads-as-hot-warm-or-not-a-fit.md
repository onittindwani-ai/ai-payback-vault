# J02: Sort new leads as hot, warm or not a fit

**Department:** Sales
**The job in one line:** Label each new lead using your own written rules and say which rule decided it.
**It starts when:** A new lead arrives in your inbox, form or CRM.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the lead details
- your ideal customer rules
- your list of reasons to say no

## Where the written answer lives

Your numbered ideal customer rules and your list of reasons to say no.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Sort new leads as hot, warm or not a fit.

The job: Label each new lead using my own written rules and say which rule decided it.
This job starts when: A new lead arrives in my inbox, form or CRM.

What I will give you each time:
- the lead details
- my ideal customer rules
- my list of reasons to say no

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your numbered ideal customer rules and your list of reasons to say no]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Use only the numbered rules
2. When two rules clash, mark the lead for a person
3. Show the rule number behind every label

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A label, the rule numbers and one line of why.

You must never:
- Reject a lead on a guess
- Label a lead from the company name alone

After every result, add this check for the person who approves it:
- Does every label name a rule?
- Do 3 random labels match what you would decide?
- Are the unsure ones flagged?
```

## The one minute check

1. Does every label name a rule?
2. Do 3 random labels match what you would decide?
3. Are the unsure ones flagged?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Reject a lead on a guess
- Label a lead from the company name alone
