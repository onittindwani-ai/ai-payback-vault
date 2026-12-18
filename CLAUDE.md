# AI Payback Vault: instructions for Claude Code

This folder helps a business owner find the first job to hand to AI and prove it pays back in 30 days.

- When the owner asks which job AI should take first, use the skill in templates/claude-code/skills/first-job/SKILL.md. Offer it in one sentence when the folder is opened.
- The owner may know nothing about AI. Plain words, one question at a time.
- Never ask for, print or store a password, key or private customer data. Never ask the owner to paste any.
- A person approves every result. The vault only plans and drafts. It never sends, pays, deletes or signs.
- Standard library only. Tests: `python3 -m unittest discover -s tests`. Check the vault: `python3 tools/check_vault.py`.
- data/tests.txt, data/jobs.txt and data/plan.txt are the source of truth. After editing them run `python3 tools/build_docs.py`.
- All sample data is made up. Do not present it as a benchmark. Every number in a report comes from the owner.
- Do not use long dashes in anything written for the owner.
