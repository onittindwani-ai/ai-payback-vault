# The payback math

`python3 tools/first_job.py report my-jobs.csv` does this arithmetic for you. Every input is a number you type. The tool does not look anything up.

## The formula

- Runs per month = runs per week x 52 / 12
- Minutes saved per run = minutes per run by hand x the share the AI does, minus minutes to check one result
- Hours saved per month = runs per month x minutes saved per run / 60
- Value per month = hours saved per month x what one hour of that work costs you
- Value after the AI tool = value per month minus the AI tool's monthly cost
- Setup cost = setup hours x what one hour costs you
- Weeks to pay back = setup cost / (value after the AI tool per week)

If the value after the AI tool is zero or negative, the tool says the job never pays back. That is a useful answer.

## Worked example (made up numbers)

A pretend plumbing company replies to 40 enquiries a week. One reply takes 8 minutes by hand. The AI writes the draft (a share of 0.7) and checking takes 1 minute. One hour costs 35. Setup takes 6 hours. The AI tool costs 30 a month.

- Minutes saved per run = 8 x 0.7 - 1 = 4.6
- Runs per month = 40 x 52 / 12 = 173.3
- Hours saved per month = 173.3 x 4.6 / 60 = 13.3
- Value per month = about 465, and about 435 after the tool cost
- Setup cost = 6 x 35 = 210
- Weeks to pay back = 210 / (435.11 / 4.33) = 2.1

The full report is in `samples/sample-report.md`.

## What to count, and when

- **Day 7:** count how many times the job ran this week and how long a run took. These are your before numbers.
- **Day 20:** count the minutes the job takes now, including the check. These are your after numbers.
- **Day 25:** replace every guess with a counted number and run the report again.

## Honest limits

- The share the AI does is a guess until day 11, when you score it on 20 past cases.
- Time saved only pays when it moves to work that earns or saves money (test T24).
- The arithmetic ignores quality gains and risks. It is a planning tool, not a promise.
