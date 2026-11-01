# Job Search Kit (Claude Cowork)

A starter kit for a daily, automated job search with Claude. It is built for international students in Germany, but works for any field.

Every day Claude does four things:

1. **Searches** LinkedIn (read only), the Bundesagentur für Arbeit job API, company job boards and English-job sites for roles that match your profile.
2. **Filters** the results by your field, seniority, language level, location and visa situation. Ads that are a bad fit (fluent German, too senior, hundreds of applicants) are left out.
3. **Prepares** up to 3–4 strong matches per day, each with a tailored one-page CV, a cover letter and a short message. Claude never sends anything or applies for you.
4. **Reports** on a private job board page and sends you a phone notification. If Gmail is connected, it also notes replies from companies.

Nothing personal is stored in this repo. Your profile, CVs and application files stay in your own folder on your computer.

## What you need

- A Claude plan with Cowork and scheduled tasks
- The Claude desktop app on your computer, with its built-in browser pane
- Python 3 with `reportlab` on your computer (`pip3 install reportlab`), plus `pdfinfo` (`brew install poppler` on a Mac)
- Optional: the Gmail connector in Claude, so replies from companies get tracked

## Start here

Read **[SETUP.md](SETUP.md)**. It takes about 30–45 minutes, and most of that is Claude interviewing you about your CV.

## What's in the repo

| Path | What it is |
|---|---|
| `SETUP.md` | Step-by-step setup for you (the human) |
| `ONBOARDING.md` | Instructions Claude follows to interview you and set everything up |
| `templates/PROFILE.template.md` | Your facts, skills, "never claim" list and writing style. Claude fills it in with you |
| `templates/STRATEGY.template.md` | What to search for and how to filter and rank. Claude fills it in with you |
| `templates/scheduled_prompt.template.md` | The daily instruction for the scheduled task |
| `kit/cv_builder.py` | Builds a one-page CV and cover letter PDF from `profile.json` |
| `kit/profile.example.json`, `kit/build_example.py` | Example profile and build script |
| `board/board.html` | The job board page Claude publishes for you, starting empty |
| `data/` | Empty tracker, watchlist and sources files to copy into your folder |
| `docs/germany_non_eu.md` | Visa, work-rule and wording notes for non-EU students. Check them yearly |
| `docs/search_sources.md` | How each job source is queried (APIs, filters) |

## Ground rules built into the kit

- Claude only uses facts from your PROFILE.md. It never invents experience, numbers, names or email addresses.
- Claude never applies, sends emails or LinkedIn messages, fills forms or signs in anywhere. You send everything yourself.
- LinkedIn is only used to find jobs. You apply on the company's own site, which usually means far fewer competing applicants than Easy Apply.
