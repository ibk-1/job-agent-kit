# Search strategy – {{NAME}} (v1, {{DATE}})

This file overrides the scheduled task prompt wherever they conflict. Change it any time, and keep old versions as STRATEGY_<date>_backup.md.

## Goal
{{ONE_SENTENCE_GOAL}} (example: "A full-time entry-level job in Germany in supply chain analytics that starts after the master's, found through low-competition channels.")

## Board
{{BOARD_URL}} (collection "jobs", banner in collection "meta", doc "latest")

## Role families (in priority order)
1. {{FAMILY_1}}: {{TYPICAL_TITLES_1}}
2. {{FAMILY_2}}: {{TYPICAL_TITLES_2}}
3. {{FAMILY_3}}: {{TYPICAL_TITLES_3}}
Also allowed: graduate / trainee programmes with a clear track in these families.
Not targeted (skip): {{SKIP_FAMILIES}}

## Search keywords
- LinkedIn (English): {{KW_EN}}
- Bundesagentur (German and English titles): {{KW_DE}}

## Job type
{{JOB_TYPES}} (for example: full-time only, or full-time + internship. Remember the work-hour limits for students in docs/germany_non_eu.md.)

## Seniority
- Main target: {{SENIORITY_MAIN}} (for example: junior / entry / graduate / 0–2 years)
- Also OK: {{SENIORITY_OK}}
- Skip: hard 3+ years, senior, lead, staff, principal, PhD required, security clearance.

## Location
Order: {{LOCATION_ORDER}} (for example: Hamburg → remote in Germany → Berlin, Munich, other cities with relocation). Germany only.

## Language
English working language is best. German "a plus" is fine. Skip ads that need German above {{MAX_GERMAN}} (for example: skip "fluent German", "sehr gute Deutschkenntnisse", B2/C1, or German-only ads that clearly need German every day).

## Visa / salary
{{VISA_NOTES}} (for example: will need an EU Blue Card after graduating. If a full-time ad states a salary clearly below the Blue Card threshold for this field, flag it in "signal". Thresholds are in docs/germany_non_eu.md.)
Minimum salary the person accepts: {{MIN_SALARY}}

## Every "todo" must pass ALL of these
a) The core of the role matches proven skills from PROFILE.md.
b) The location fits.
c) No German requirement above the limit.
d) Realistic competition: fewer than ~100 LinkedIn applicants, OR posted less than 72 h ago, OR a company with fewer than ~2,000 people and no big applicant count, OR a graduate programme.
e) Seniority as above.
At most 3–4 "todo" rows per day (with documents). Other relevant finds become "check" rows (no documents).

## Low-competition channels
- LinkedIn is for finding jobs only. Never plan an Easy Apply. Find the same job on the company's careers page or ATS and put that link in "link". The LinkedIn link goes in "notes".
- If the ad or the company's public pages name the hiring manager or team lead, put their name and title in "contact". Never guess email addresses.
- Mid-size companies (about 200–2,000 employees) are the sweet spot. watchlist.csv rows whose notes start with "MID-SIZE target" are checked every run.
- Early-bird rule: a mid-size company role posted less than 48 h ago that passes the filters gets priority 1.
- More than 200 LinkedIn applicants: skip, unless there is a direct contact or referral route (then make it a "check" row with that contact).

## Ranking
Priority 1 = strong fit + realistic chance. 2 = good. 3 = stretch.
Bonus: preferred city or remote, English team, junior, small applicant pool, named contact, salary stated above the threshold.

## Documents
- CV: kit/cv_builder.py build_cv() from profile.json, one page, 12–18 skills in the ad's wording, max 3 projects.
- Cover letter (portal applications only): build_letter(), English, 230–330 words. For email applications, the email body is the letter.
- References as separate files for German companies and for portals asking for Zeugnisse.

## Follow-ups and reviews
- Small and mid-size companies: follow-up reminder 7 days after applying, listed in the daily report.
- Mondays: weekly review of applications and responses per role family and channel. After ~15 applications in a family with 0 responses, suggest rethinking that family.

## Weekly extras (Mondays)
- Add 5–10 new mid-size target companies to watchlist.csv.
- 5 LinkedIn outreach drafts (max 300 characters each) to team leads at target companies, saved to linkedin/outreach_<date>.md. The person sends them.
- {{OPTIONAL_UNSOLICITED}} (for example: 3 unsolicited application emails to local companies with a public jobs address, as board rows with status "todo").
