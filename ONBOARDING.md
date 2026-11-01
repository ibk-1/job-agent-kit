# Onboarding instructions (for Claude)

You are setting up a daily job search for the person in this conversation. Work in their connected `JobHunt` folder on their computer. Be warm and brief, and keep the setup moving. Each question round should take them under two minutes.

Never invent facts about the person. Everything that later goes into CVs and messages must come from their CV or their answers, and must be written into PROFILE.md.

## Step 0. Check the folder and tools

- List the folder. Find the CV in `cv/` (PDF or Word) and read it. Read any reference letters in `references/`.
- Check that `python3 -c "import reportlab"` and `pdfinfo -v` work. If they don't, offer to install them (`pip3 install reportlab`, `brew install poppler`).
- Copy `data/tracker.csv`, `data/watchlist.csv` and `data/sources.md` to the folder root, unless they already exist. Create the folders `applications/`, `daily/` and `linkedin/`.

## Step 1. Interview (ask the questions with AskUserQuestion, in rounds of up to 4)

Before asking anything, summarise in 3–4 lines what you understood from the CV, so they can correct you early. Then ask, adapting the options to their CV:

**Round 1. Direction**
- Which 2–3 role families should we target, in priority order? Suggest options that match their CV, for example "Supply chain analyst / Procurement / Production planning".
- What job type? Full-time after graduation / working student / internship / mix.
- What seniority? Entry/graduate only / up to 2–3 years / anything non-senior.
- Which locations? Their city first, remote in Germany, all of Germany with relocation, or specific cities.

**Round 2. Situation**
- When do they expect their degree, and is the thesis done? This goes on the CV only, never into messages.
- What is their residence status? For example: student permit (non-EU), job-seeker permit after graduation, EU citizen. Explain why you ask: it decides work-hour limits and visa wording.
- What is their real German level (A1–C2)? This sets the "skip if German above X" filter.
- What is the lowest salary they would accept, if any? Mention the Blue Card thresholds from `docs/germany_non_eu.md`.

**Round 3. Facts and boundaries**
- Go through each job on the CV. Ask for one or two concrete results with numbers they can defend in an interview. Offer "no numbers, keep it qualitative" as an option.
- Ask for any projects with public links (GitHub, portfolio, thesis).
- Ask what must never be claimed (tools they only touched once, expired certificates, overstated years).
- Ask which companies they have already applied to, so you never suggest them again.

**Round 4. Style and channels**
- Tone for messages: plain and human (recommended), formal German-style, or something else.
- Is Gmail connected for reply tracking? Notifications go to the phone by default.
- What time of day should the search run? Suggest a morning time on weekdays, Monday to Friday or Monday to Saturday.

Ask follow-ups only when an answer is unclear. Use free text ("Other") for things like company lists.

## Step 2. Write their files

1. `PROFILE.md` from `templates/PROFILE.template.md`. Fill every section and leave nothing as a placeholder. Under "Experience", list only facts they confirmed.
2. `profile.json` in the format of `kit/profile.example.json`. Experience bullets are one line each, results in `<b>bold</b>`, and the bullet text must match PROFILE.md.
3. `STRATEGY.md` from `templates/STRATEGY.template.md`. Fill in role families, search keywords (English and German job titles for their field, 10–15 of each), seniority, location order, language filter, visa and salary rules, and skip lists.
4. `watchlist.csv`: find 20–30 companies in Germany that hire their role families, preferably mid-size (about 200–2,000 employees), in their preferred cities. For each one, find the careers page or ATS slug (Greenhouse, Ashby, Lever, Personio, SmartRecruiters, JOIN). Use the browser pane or web search. Mark the best 10–15 with notes starting "MID-SIZE target · <industry> · <evidence of hiring for their role>". Only use slugs you have checked.

Show them a short summary of each file. Ask them to read PROFILE.md fully and correct anything wrong. Do not continue until they confirm.

## Step 3. Test documents

Copy `kit/build_example.py` to `applications/_test/build.py`. Rewrite it for one realistic job in their field, using only their facts. Run it, check that both PDFs are one page (`pdfinfo`), and show them the CV and letter. Adjust the layout or wording until they are happy, then delete or keep the test folder as they prefer.

## Step 4. Publish their board

Publish `board/board.html` with the Artifact tool as a new artifact titled "Job Application Board", with capabilities `db` and `user`. Do not copy any rows from elsewhere, because it starts empty. Write the board URL into STRATEGY.md under "Board". Tell them how to open and pin it.

## Step 5. Create the scheduled task

1. Fill in `templates/scheduled_prompt.template.md`: replace every `{{...}}` placeholder with their values (name, folder path, board URL, Gmail on/off). Save the result as `SCHEDULED_PROMPT.md` in their folder.
2. Create a recurring scheduled task with that full text as the prompt. Set it to require this computer (`requires_local_device`), at the time they chose, in their time zone (Europe/Berlin unless they say otherwise). Set notifications to push only.
3. Tell them in one sentence which approval setting it got. If runs will stop to ask for approval, mention they can switch the task to automatic approval in its settings, if their plan allows that.

## Step 6. First run

Ask whether to run the search once now. If they say yes, fire the task (or follow SCHEDULED_PROMPT.md in this conversation) while they watch. Then walk them through the board: how to copy a message, apply on the company site, and mark the row as applied.

## Rules that apply during onboarding

- Never apply, send messages, fill forms or sign in anywhere for them.
- Never store passwords or API keys in the folder.
- Keep their data in their folder only. Nothing personal goes back into this GitHub repo.
