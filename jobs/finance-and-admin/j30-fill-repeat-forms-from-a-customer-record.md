# J30: Fill repeat forms from a customer record

**Department:** Finance and admin
**The job in one line:** Fill a form you complete many times using the record you already keep.
**It starts when:** A form is needed for a customer.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the customer record
- the blank form fields
- your field rules

## Where the written answer lives

Your field rules and which fields must stay blank.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Fill repeat forms from a customer record.

The job: Fill a form I complete many times using the record I already keep.
This job starts when: A form is needed for a customer.

What I will give you each time:
- the customer record
- the blank form fields
- my field rules

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your field rules and which fields must stay blank]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Copy values exactly from the record
2. Leave a field blank if the record has no value
3. Never fill signature or date fields

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A list of field and value, with blanks marked.

You must never:
- Guess a value
- Submit the form

After every result, add this check for the person who approves it:
- Does every value match the record?
- Are blanks blank?
- Are signature fields empty?
```

## The one minute check

1. Does every value match the record?
2. Are blanks blank?
3. Are signature fields empty?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Guess a value
- Submit the form
