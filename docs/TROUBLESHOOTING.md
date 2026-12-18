# If something does not work

| What you see | What to do |
| --- | --- |
| `python3: command not found` | Install Python from python.org, or skip the tool and use `01-PASTE-THIS-INTO-YOUR-AI.md` in any AI chat. |
| `Problem: The file is missing these columns` | Make a fresh file: `python3 tools/first_job.py template my-jobs.csv`, then copy your rows in. |
| `write y or n` | Each of the 25 test columns needs y or n, nothing else. |
| No job passes all 3 gates | See the last section of `02-THE-3-GATES.md`. |
| The AI invents facts | Your written answer is missing the fact. Add it to the answer and run the past cases again. |
| The check takes longer than a minute | Put the input next to the result and cut the check to 3 things. If it still takes longer, the job fails gate 3. |
| The checker says a document is out of date | Run `python3 tools/build_docs.py`. |
