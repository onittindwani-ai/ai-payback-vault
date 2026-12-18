# J07: Draft proposals from your own template

**Department:** Sales
**The job in one line:** Fill your proposal template from the scope notes and your price list.
**It starts when:** A lead says yes to a quote.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the scope notes
- your proposal template
- your price list

## Where the written answer lives

Your proposal template and your price list.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Draft proposals from my own template.

The job: Fill my proposal template from the scope notes and my price list.
This job starts when: A lead says yes to a quote.

What I will give you each time:
- the scope notes
- my proposal template
- my price list

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your proposal template and your price list]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Keep the template sections in order
2. Take every price from the list
3. List missing scope as open questions at the top

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A full proposal draft plus a short list of open questions.

You must never:
- Add terms that are not in my template
- Invent scope the notes do not mention

After every result, add this check for the person who approves it:
- Does every price match the list?
- Are the open questions real?
- Are all sections in order?
```

## The one minute check

1. Does every price match the list?
2. Are the open questions real?
3. Are all sections in order?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Add terms that are not in your template
- Invent scope the notes do not mention
