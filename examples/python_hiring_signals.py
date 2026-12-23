#!/usr/bin/env python3
"""Minimal Python 3 example for the DACH Hiring Signals API on RapidAPI.

Uses only the Python standard library (no pip install required).
Subscribe (Free tier: 100 req/month):
https://rapidapi.com/p4and4/api/dach-hiring-signals-job-postings-api
"""

import json
import os
import sys
import urllib.parse
import urllib.request

RAPIDAPI_HOST = "dach-hiring-signals-job-postings-api.p.rapidapi.com"
BASE_URL = f"https://{RAPIDAPI_HOST}"


def fetch_jobs(api_key: str, params: dict[str, str]) -> dict:
    query = urllib.parse.urlencode(params)
    url = f"{BASE_URL}/v1/jobs?{query}"
    req = urllib.request.Request(
        url,
        headers={
            "x-rapidapi-key": api_key,
            "x-rapidapi-host": RAPIDAPI_HOST,
            "Accept": "application/json",
        },
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    api_key = os.environ.get("RAPIDAPI_KEY", "YOUR_RAPIDAPI_KEY")
    if api_key == "YOUR_RAPIDAPI_KEY":
        print(
            "Set RAPIDAPI_KEY in your environment first (export RAPIDAPI_KEY=...).",
            file=sys.stderr,
        )
        return 1

    payload = fetch_jobs(
        api_key,
        {
            "country": "DE",
            "freshness": "7d",
            "limit": "10",
        },
    )
    meta = payload.get("meta", {})
    print(
        f"Returned {meta.get('returned')} of {meta.get('total')} matching postings "
        f"(snapshot_at={meta.get('snapshot_at')}):"
    )
    for job in payload.get("data", []):
        print(
            f"- [{job.get('country')}] {job.get('company')} | {job.get('role')} "
            f"({job.get('ats_system')}) -> {job.get('source_url')}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
