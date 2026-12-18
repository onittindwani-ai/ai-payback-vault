# The 30 day payback plan

One step a day. Most days take under an hour. Week 1 picks the job, week 2 tests it on past cases, week 3 runs it live with a person approving every result, week 4 proves the payback and picks job two.


## Week 1: pick the job

### Day 1: List 10 jobs

Write down 10 jobs people in your business repeat every week. Copy templates/jobs-template.csv and fill the first column.

**Done when:** You have 10 job names.

### Day 2: Answer the 25 tests

For each job, answer the 25 payback tests with y or n. Use python3 tools/first_job.py interview, or paste 01-PASTE-THIS-INTO-YOUR-AI.md into your AI.

**Done when:** Every job has 25 answers.

### Day 3: Rank and pick

Run python3 tools/first_job.py rank my-jobs.csv. Take the top job that passed all 3 gates.

**Done when:** You have one first job.

### Day 4: Write the one page answer

Copy templates/answer-sheet.md and write the rules for the job on one page, in plain words.

**Done when:** The answer fits on one page.

### Day 5: Collect 20 past cases

Find 20 real past inputs with the result you would be happy with. Remove names you are not allowed to share.

**Done when:** You have 20 cases in one folder.

### Day 6: Write the one minute check

Copy templates/one-minute-check.md. Write the 3 things a person looks at to tell right from wrong.

**Done when:** A stranger could run the check.

### Day 7: Count the before number

Count how many times the job ran this week and how long each took.

**Done when:** You have runs per week and minutes per run.


## Week 2: build and test on past cases

### Day 8: Paste the job prompt

Open the matching card in jobs/. Paste its prompt into your AI. Paste your one page answer where it says.

**Done when:** The AI replies in the format you asked for.

### Day 9: Run 5 past cases

Give the AI 5 of your 20 past cases. Compare each result to your good result.

**Done when:** You know which of the 5 matched.

### Day 10: Fix the rules

Every miss means a missing or unclear rule. Add the rule to your one page answer, not to the chat.

**Done when:** Each miss has a written rule.

### Day 11: Run all 20

Run all 20 past cases and mark each right or wrong with your one minute check.

**Done when:** You have a score out of 20.

### Day 12: Set your pass mark

Decide how many of 20 must be right before a person approves live results. Write the number down.

**Done when:** The pass mark is written.

### Day 13: Write what the AI must never do

List 3 things the AI must never do in this job and the sign that means send it to a person.

**Done when:** The never list is in the prompt.

### Day 14: Dry run

Run one full day of live inputs but send nothing. Only compare.

**Done when:** One day compared, nothing sent.


## Week 3: live with approval

### Day 15: Go live with approval

Run the job live. A person approves every result before it goes anywhere.

**Done when:** The first live results went out approved.

### Day 16: Log every miss

Keep a miss log: what the AI got wrong, and the rule that fixes it.

**Done when:** The log exists and has a column for the fix.

### Day 17: Fix the misses

Put every fix into the one page answer. Run the 20 cases again.

**Done when:** The score did not go down.

### Day 18: Hold the volume

Run the full normal volume, still with approval.

**Done when:** A full day at normal volume.

### Day 19: Time the check

Time how long approval takes per result.

**Done when:** You have minutes per check.

### Day 20: Count the minutes

Count the minutes the job takes now, including the check.

**Done when:** You have an after number.

### Day 21: Week 3 review

Fill templates/payback-report.md with the week's numbers.

**Done when:** A one page report with real numbers.


## Week 4: prove it and choose job two

### Day 22: Handle exceptions

Write down every exception the AI sent to a person and how it was handled.

**Done when:** Exceptions have a written rule or stay with a person.

### Day 23: Compare to day 7

Put the before number from day 7 next to the after number from day 20.

**Done when:** You see the difference in minutes.

### Day 24: Add the AI cost

Write what the AI tool costs per month and what setup took in hours.

**Done when:** You have monthly cost and setup hours.

### Day 25: Calculate the payback

Run python3 tools/first_job.py report my-jobs.csv with your real numbers.

**Done when:** The report shows weeks to pay back.

### Day 26: Decide keep, change or stop

If it pays back and the miss log is shrinking, keep it. If not, change the rules or stop and say why.

**Done when:** A decision is written down.

### Day 27: Write the handover

Write the 1 page answer, the prompt, the check and the miss log into one folder anyone can find.

**Done when:** Someone else could run the job.

### Day 28: Pick the second job

Go back to your ranked list. Take the next job that passed all 3 gates.

**Done when:** The second job is chosen.

### Day 29: Run the gates on it

Check the second job against the 3 gates with real numbers.

**Done when:** It passes or you choose another.

### Day 30: Final payback report

Fill the report for job one and write the plan for job two.

**Done when:** Job one is proven or stopped, and job two has a start date.
