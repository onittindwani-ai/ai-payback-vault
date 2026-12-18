# J06: Update CRM fields after a call

**Department:** Sales
**The job in one line:** Turn call notes into the exact fields your CRM needs.
**It starts when:** Call notes are saved.

## Before you paste

This job passes the first gate only if the right answer is written down (test T02) and a person can check the result in a minute (test T03). Fill the three brackets in the prompt: your written answer, your good examples and your pass mark. Then test it on 20 past cases before it touches live work (plan days 9 to 14).

## What the AI needs each time

- the call notes
- your CRM field list with allowed values
- the current record

## Where the written answer lives

Your CRM field list with the allowed values for each field.

## The prompt (paste into Claude, ChatGPT or Codex)

```text
You are helping me with one job only: Update CRM fields after a call.

The job: Turn call notes into the exact fields my CRM needs.
This job starts when: Call notes are saved.

What I will give you each time:
- the call notes
- my CRM field list with allowed values
- the current record

My written answer. Use only this:
[PASTE YOUR WRITTEN ANSWER HERE: your CRM field list with the allowed values for each field]

My examples of good results:
[PASTE 3 TO 5 GOOD PAST RESULTS HERE]

Rules, in order of importance:
1. Fill a field only when the notes support it
2. Leave it blank when unsure
3. Use only allowed values

If a needed fact is missing, or two rules clash, stop and tell me exactly what is missing. Do not guess.

Give me: A table of field, value and the sentence in the notes that supports it.

You must never:
- Overwrite a field with a guess
- Add a field that is not in my list

After every result, add this check for the person who approves it:
- Is every value allowed?
- Does each value have a supporting sentence?
- Were blanks left blank?
```

## The one minute check

1. Is every value allowed?
2. Does each value have a supporting sentence?
3. Were blanks left blank?

Pass mark before a person approves live results: [YOUR PASS MARK, for example 18 of 20 past cases right].

## Your payback numbers

- Runs per week: [   ]
- Minutes per run by hand: [   ]
- Minutes to check one result: [   ]

Put these into `python3 tools/first_job.py interview`.

## Never forget

- Overwrite a field with a guess
- Add a field that is not in your list
