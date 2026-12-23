# n8n HTTP Request Node Setup (RapidAPI)

Configure a standard **HTTP Request** node in n8n to query the [DACH Hiring Signals API on RapidAPI](https://rapidapi.com/p4and4/api/dach-hiring-signals-job-postings-api).

## Node settings

- **Method:** `GET`
- **URL:** `https://dach-hiring-signals-job-postings-api.p.rapidapi.com/v1/jobs`
- **Authentication:** `Generic Credential Type` → `Header Auth` (recommended, so the key is not hardcoded in the workflow JSON)
  - Credential Header Name: `x-rapidapi-key`
  - Credential Value: `YOUR_RAPIDAPI_KEY`
- **Send Headers:** `On`
  - `x-rapidapi-host`: `dach-hiring-signals-job-postings-api.p.rapidapi.com`
- **Send Query Parameters:** `On`
  - `country`: `DE,AT,CH`
  - `freshness`: `24h`
  - `limit`: `50`

## Splitting items

1. Connect a **Split Out** node after the HTTP Request node.
2. Set **Fields To Split Out** to `data`.
3. Each item now exposes `id`, `company`, `role`, `location`, `country`, `ats_system`, `published_at`, `source_url`, `seniority`, `workplace_type`, and `industry`.
4. Use `id` for deduplication (e.g. in your CRM or database) and always link back to `source_url`.
