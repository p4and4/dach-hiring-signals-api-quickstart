#!/usr/bin/env node
/**
 * Minimal Node.js 18+ example for the DACH Hiring Signals API on RapidAPI.
 * Uses native fetch (no npm dependencies).
 * Subscribe (Free tier: 100 req/month):
 * https://rapidapi.com/p4and4/api/dach-hiring-signals-job-postings-api
 */

const RAPIDAPI_HOST = 'dach-hiring-signals-job-postings-api.p.rapidapi.com';
const BASE_URL = `https://${RAPIDAPI_HOST}`;

const apiKey = process.env.RAPIDAPI_KEY || 'YOUR_RAPIDAPI_KEY';
if (apiKey === 'YOUR_RAPIDAPI_KEY') {
  console.error('Set RAPIDAPI_KEY in your environment first: export RAPIDAPI_KEY=...');
  process.exit(1);
}

const params = new URLSearchParams({
  country: 'DE',
  freshness: '7d',
  limit: '10',
});

const res = await fetch(`${BASE_URL}/v1/jobs?${params.toString()}`, {
  method: 'GET',
  headers: {
    'x-rapidapi-key': apiKey,
    'x-rapidapi-host': RAPIDAPI_HOST,
    Accept: 'application/json',
  },
});

if (!res.ok) {
  console.error(`Request failed with HTTP ${res.status}:`, await res.text());
  process.exit(1);
}

const payload = await res.json();
console.log(
  `Returned ${payload.meta.returned} of ${payload.meta.total} postings (snapshot_at=${payload.meta.snapshot_at}):`,
);
for (const job of payload.data) {
  console.log(`- [${job.country}] ${job.company} | ${job.role} (${job.ats_system}) -> ${job.source_url}`);
}
