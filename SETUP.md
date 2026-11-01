# Setup (for you)

You need about 30–45 minutes, your current CV (PDF or Word), and any reference letters or Arbeitszeugnisse you have.

## 1. Get the files onto your computer

1. Create a folder, for example `~/Workspace/JobHunt`.
2. Download this repo into it. On GitHub, use **Code → Download ZIP** and unzip it into that folder, or use `git clone` if you know git.
3. Put your CV into `JobHunt/cv/` and any reference letters into `JobHunt/references/`. Create those two folders if they don't exist.

Your personal files stay in this folder. They are listed in `.gitignore`, so they are never uploaded to GitHub, even if you use git.

## 2. Install the tools

Open the Terminal and run:

```
pip3 install reportlab
brew install poppler      # Mac, for pdfinfo. On Linux: sudo apt install poppler-utils
```

Not sure how to do this? Claude can check and install them for you in step 4.

## 3. Prepare Claude

1. Install the **Claude desktop app** and sign in.
2. Start a new **Cowork** conversation and connect your `JobHunt` folder with **Add folder**.
3. Optional: in Settings → Connectors, connect **Gmail**. Claude then tracks replies from companies (read only).
4. Allow phone notifications in the Claude mobile app. That's where your daily summary arrives.

## 4. Let Claude interview you

In that Cowork conversation, send:

> Read ONBOARDING.md in my JobHunt folder and set up my daily job search. My CV is in the cv folder.

Claude will:
- Read your CV, then ask you questions in a few short rounds: your field, target roles, seniority, cities, German level, visa status, graduation date, salary floor and things you never want claimed.
- Write `PROFILE.md`, `STRATEGY.md` and `profile.json` for you to review. Read them carefully. Everything Claude writes later comes from these files.
- Build a first company watchlist for your field.
- Make and show you a test CV and cover letter.
- Publish your private job board page.
- Create the daily scheduled task. You approve it and choose the time.
- Run the search once while you watch.

## 5. Day to day

- Open the board, pick a "To apply" row, copy the message and attach the listed files. Apply on the company site yourself, then set the row to **Applied**.
- To change what Claude searches for, tell Claude in any Cowork chat (for example, "stop showing consulting roles") and ask it to update STRATEGY.md.
- Check `docs/germany_non_eu.md` once a year. Salary thresholds for the Blue Card change every January.

## Privacy

Your PROFILE.md, profile.json, CVs, references, tracker and applications contain personal data. Don't commit them to any public repo.
