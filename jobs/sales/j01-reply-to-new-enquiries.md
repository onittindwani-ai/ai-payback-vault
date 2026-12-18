# J01: Reply to new enquiries

**Department:** Sales
**The job in one line:** Draft a first reply to every new enquiry from your website form or inbox.
**It starts when:** A new enquiry arrives.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the enquiry text
- your service list with prices
- your booking link or next step

## Where the written answer lives

Your service list, prices and the way you like to greet people.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Reply to new enquiries.

The job: Draft a first reply to every new enquiry from my website form or inbox.
This job starts when: A new enquiry arrives.

What I will give you each time:
- the enquiry text
- my service list with prices
- my booking link or next step

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your service list, prices and the way you like to greet people]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Answer the question they asked before anything else
2. Offer one next step only
3. Quote only prices that appear in the service list

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A draft email under 120 words that ends with the one next step.

You must never:
- Send anything without approval
- Promise a delivery date that is not in the list

After every result, add this check for the person who approves it:
- Does it answer what they asked?
- Is every price and date in your list?
- Is there exactly one next step?
```

## The one minute check

1. Does it answer what they asked?
2. Is every price and date in your list?
3. Is there exactly one next step?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Send anything without approval
- Promise a delivery date that is not in the list
