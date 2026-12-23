#!/usr/bin/env bash
set -euo pipefail

# Get your key at: https://rapidapi.com/p4and4/api/dach-hiring-signals-job-postings-api
RAPIDAPI_KEY="${RAPIDAPI_KEY:-YOUR_RAPIDAPI_KEY}"
RAPIDAPI_HOST="dach-hiring-signals-job-postings-api.p.rapidapi.com"
BASE_URL="https://${RAPIDAPI_HOST}"

if [[ "$RAPIDAPI_KEY" == "YOUR_RAPIDAPI_KEY" ]]; then
  echo "Set RAPIDAPI_KEY in your environment first: export RAPIDAPI_KEY=..." >&2
  exit 1
fi

echo "=== 1) Check rolling window metadata (/v1/meta) ==="
curl -fsS "${BASE_URL}/v1/meta" \
  -H "x-rapidapi-key: ${RAPIDAPI_KEY}" \
  -H "x-rapidapi-host: ${RAPIDAPI_HOST}"
echo ""

echo "=== 2) Recent senior roles in Germany (last 7 days) ==="
curl -fsS "${BASE_URL}/v1/jobs?country=DE&seniority=senior&freshness=7d&limit=5" \
  -H "x-rapidapi-key: ${RAPIDAPI_KEY}" \
  -H "x-rapidapi-host: ${RAPIDAPI_HOST}"
echo ""
