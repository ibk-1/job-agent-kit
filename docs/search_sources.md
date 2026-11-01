# How each source is queried

These notes are tested from real runs. Run the fetches with `javascript_tool` in a browser-pane tab that is already open on the right site (same origin). The cloud container's curl is usually blocked by its proxy.

## LinkedIn guest jobs API (discovery only, never apply here)
- Open a tab on `https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?...` first.
- Search: `/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=<kw>&location=Germany&f_JT=F&f_E=2&f_TPR=r259200&start=0`
  - `f_JT`: F full-time, I internship, P part-time. `f_E`: 1 internship, 2 entry, 3 associate.
  - `f_TPR=r259200` = 72 h, `r604800` = 7 days. `start=0,25` gives 2 pages.
- Parse the HTML with DOMParser: `li` → `a.base-card__full-link` (job id in the URL), `.base-search-card__title`, `.base-search-card__subtitle`, `.job-search-card__location`, `time[datetime]`.
- Detail: `/jobs-guest/jobs/api/jobPosting/<id>` → `.show-more-less-html__markup` (text), `.num-applicants__caption` (applicants), `.posted-time-ago__text`, `.description__job-criteria-item`.
- Run the loop in the background (store results on `window`, ~2 s between requests) and poll it. This avoids tool timeouts.

## Bundesagentur für Arbeit (Jobsuche API)
- Open a tab on `https://rest.arbeitsagentur.de/...` first.
- Search: `GET /jobboerse/jobsuche-service/pc/v6/jobs?was=<kw>&size=100&angebotsart=1&veroeffentlichtseit=2` with header `X-API-Key: jobboerse-jobsuche`.
  - `angebotsart`: 1 Arbeit, 34 Praktikum/Trainee, 4 Ausbildung. In tests, `veroeffentlichtseit` was not reliable, so check dates in the details.
  - The response list is `ergebnisliste`, with fields `stellenangebotsTitel`, `firma`, `referenznummer`.
- Details: `GET /jobboerse/jobsuche-service/pc/v4/jobdetails/<base64(refnr)>` with the same header. Use `stellenangebotsBeschreibung`, `stellenlokationen`, `datumErsteVeroeffentlichung` and `externeURL`. The external URL often leads to the company page.
- Many mid-size German companies post only here or on StepStone.

## Company job boards (ATS)
- Greenhouse: tab on `https://boards-api.greenhouse.io/...`, then `/v1/boards/<slug>/jobs` (`title`, `location.name`, `first_published`, `absolute_url`).
- Ashby: tab on `https://api.ashbyhq.com/...`, then `/posting-api/job-board/<slug>` (`title`, `location`, `secondaryLocations`, `publishedAt`, `employmentType`, `descriptionPlain`, `jobUrl`).
- Lever: tab on `https://api.lever.co/...`, then `/v0/postings/<slug>?mode=json` (`text`, `categories`, `createdAt`, `hostedUrl`).
- Personio: open `https://<slug>.jobs.personio.de/xml` (some use `.jobs.personio.com`), then parse `<position>` with `<id>`, `<name>`, `<office>`, `<createdAt>`. The job page is `https://<slug>.jobs.personio.de/job/<id>`.
- SmartRecruiters: `https://api.smartrecruiters.com/v1/companies/<id>/postings?country=de`.
- JOIN: `https://join.com/companies/<slug>`, read with get_page_text.
- To find an unknown company's ATS, try the Greenhouse/Ashby slug (a 404 means not there), or open their careers page and look at where the "Apply" links point.

## English-job sites
- Arbeitnow API: tab on `https://www.arbeitnow.com/api/job-board-api`, then `/api/job-board-api?page=1..4` (`title`, `company_name`, `location`, `created_at` as Unix seconds, `tags`, `url`).
- jobswithoutgerman.de: `/jobs/<city>/` and the Germany lists. Read them with get_page_text.

## Notes
- WebFetch may ask for approval per URL in unattended runs. Prefer the browser pane.
- Log every source in sources.md with date, tool, status, scanned and relevant.
