# DACH Hiring Signals API — Quickstart

Minimal code examples and workflow configs for the **[DACH Hiring Signals / Job Postings API on RapidAPI](https://rapidapi.com/p4and4/api/dach-hiring-signals-job-postings-api)**.

## What this API provides

A fast JSON REST API returning recently published job posting **metadata** from ~250 curated German, Austrian, and Swiss (DACH) employer career feeds across 9 applicant tracking systems (Personio, Greenhouse, Lever, Ashby, Recruitee, SmartRecruiters, Teamtailor, softgarden, d.vinci).

- **Metadata only, always with original link:** Returns `company`, `role`, `location`, `locations`, `country`, `ats_system`, `published_at`, `source_url`, `department`, `employment_types`, `seniority`, `workplace_type`, `remote`, and `industry`.
- **No job-ad full texts and no recruiter/personal contact data.** Every record links back to the original job posting via `source_url`, where the posting and all rights in it remain with the employer.
- **Rolling window:** Serves the ~1,000 most recently published postings from the latest source refresh (not a full DACH job market inventory and no data from LinkedIn, StepStone, Indeed, XING, or Bundesagentur für Arbeit).

## Typical B2B use cases

- **B2B Sales Signals:** Alert your sales team when a DACH account starts hiring for trigger roles (e.g., `Account Executive`, `Head of Finance`, `DevOps`).
- **CRM Enrichment:** Tag accounts in HubSpot, Pipedrive, or Attio with current hiring departments, seniority levels, and ATS stack.
- **Daily Hiring Digests:** Pipe new DACH postings from the last 24h or 7d into Slack, Microsoft Teams, or Google Sheets via Make or n8n.

## Quickstart (Free Tier: 100 requests/month)

1. Subscribe to the Free plan (100 requests/month, hard limit) on RapidAPI:
   **https://rapidapi.com/p4and4/api/dach-hiring-signals-job-postings-api**
2. Copy your `X-RapidAPI-Key` from the RapidAPI dashboard.
3. Call `GET /v1/jobs` or `GET /v1/meta` via the RapidAPI host:

```bash
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"

curl -sS "https://dach-hiring-signals-job-postings-api.p.rapidapi.com/v1/jobs?country=DE&freshness=7d&limit=5" \
  -H "x-rapidapi-key: $RAPIDAPI_KEY" \
  -H "x-rapidapi-host: dach-hiring-signals-job-postings-api.p.rapidapi.com"
```

## Endpoints & key filters

| Endpoint | Purpose |
| --- | --- |
| `GET /v1/jobs` | Query job posting metadata with filters (`q`, `company`, `location`, `department`, `ats`, `country`, `seniority`, `workplace_type`, `employment_type`, `remote`, `freshness`, `published_after`, `limit`, `offset`) |
| `GET /v1/meta` | Inspect the current rolling window size, snapshot timestamp, and counts by ATS and country |
| `GET /v1/health` | Liveness check (`{"status":"ok"}`) |

## Example JSON response (`GET /v1/jobs?country=DE&limit=1`)

```json
{
  "data": [
    {
      "id": "smartrecruiters:DreesSommerSE:744000168740079",
      "company": "Drees & Sommer SE",
      "role": "(Senior) Bauingenieur (w/m/d) Tiefbauplanung Energieinfrastruktur",
      "location": "Dresden, SN, Germany",
      "locations": ["Dresden, SN, Germany"],
      "country": "DE",
      "ats_system": "smartrecruiters",
      "published_at": "2026-12-23T13:01:15.982Z",
      "source_url": "https://jobs.smartrecruiters.com/DreesSommerSE/744000168740079",
      "department": "Project Management",
      "employment_types": ["full_time"],
      "seniority": "senior",
      "workplace_type": "onsite",
      "remote": false,
      "industry": "industrial-climate"
    }
  ],
  "meta": {
    "returned": 1,
    "total": 829,
    "limit": 1,
    "offset": 0,
    "has_more": true,
    "snapshot_at": "2026-12-23T13:01:33.842Z",
    "snapshot_age_hours": 0.2,
    "stale": false,
    "request_id": "3278c0b6-d5cd-40e1-94cb-7cc4a13f5894"
  },
  "attribution": {
    "mode": "metadata_only",
    "note": "Metadata only. Always follow source_url for the original job posting; all rights remain with the employer."
  }
}
```

## Included examples

- `examples/curl.sh` — Shell examples for `/v1/meta` and filtered `/v1/jobs` queries
- `examples/python_hiring_signals.py` — Zero-dependency Python 3 script (`urllib`)
- `examples/node_hiring_signals.mjs` — Node.js 18+ script using native `fetch`
- `examples/make-http-setup.md` — Step-by-step Make.com HTTP module configuration
- `examples/n8n-http-request.md` — n8n HTTP Request node configuration for RapidAPI

## Data notice & support

- Always follow `source_url` before acting on a posting; third-party ATS feeds can occasionally be incomplete or outdated.
- Support / takedown requests: `p4and4@outlook.de` (or via RapidAPI).

## License

MIT — see [LICENSE](./LICENSE).
