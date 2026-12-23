# Make.com HTTP Module Setup

Use the built-in **HTTP > Make a request** module in Make.com to pull fresh DACH hiring signals into HubSpot, Pipedrive, Airtable, Google Sheets, or Slack.

## Prerequisites

- Subscribe to the API on RapidAPI (Free tier: 100 requests/month):
  https://rapidapi.com/p4and4/api/dach-hiring-signals-job-postings-api
- Copy your `x-rapidapi-key`.

## Step-by-step configuration

1. Add a **Schedule** trigger (for example, once daily at 08:00 CET).
2. Add the **HTTP — Make a request** module:
   - **URL:** `https://dach-hiring-signals-job-postings-api.p.rapidapi.com/v1/jobs`
   - **Method:** `GET`
   - **Headers:**
     - `x-rapidapi-key`: `YOUR_RAPIDAPI_KEY`
     - `x-rapidapi-host`: `dach-hiring-signals-job-postings-api.p.rapidapi.com`
   - **Query String** (adjust to your ICP):
     - `country`: `DE` (or `DE,AT,CH`)
     - `freshness`: `24h` (for daily runs) or `7d` (for weekly runs)
     - `q`: e.g. `Account Executive` (optional)
     - `limit`: `50` (max `100`)
   - **Parse response:** `Yes`
3. Add a **Flow Control — Iterator** module:
   - **Array:** `{{1.data.data}}` (the `data` array from the parsed JSON response).
4. Map the metadata fields in your downstream module (CRM, Sheets, Slack):
   - Deduplication key: `id`
   - Company: `company`
   - Role: `role`
   - Location / Country: `location`, `country`
   - ATS system: `ats_system`
   - Publication date: `published_at`
   - Original posting link: `source_url`

## Best practices

- Deduplicate on `id` (e.g. `personio:tanso:2946373`) so repeated runs do not create duplicate CRM records.
- Always store or link `source_url` — the API delivers metadata only, not job-ad full texts.
