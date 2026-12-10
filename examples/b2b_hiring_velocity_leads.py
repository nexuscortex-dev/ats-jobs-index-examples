"""Find fast-growing US B2B companies hiring engineers (1 row per company, agency-free)
and export a Clay/Apollo-ready CSV with clean company domains and 7-day hiring velocity.

Requires:
    pip install -r requirements.txt
    export APIFY_TOKEN="apify_api_..."

Actor page:
    https://apify.com/nexuscortex/ats-jobs-index?utm_source=github&utm_medium=ats-jobs-index-examples
"""
import csv
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "nexuscortex/ats-jobs-index"
OUT_CSV = "fast_growing_companies.csv"


def main():
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first (Apify free tier includes $5/mo = ~2,000 jobs).")

    client = ApifyClient(token)
    run_input = {
        "keywords": ["software engineer"],
        "countries": ["US"],
        "minCompanyNewJobs7d": 5,
        "maxPerCompany": 1,
        "removeAgencies": True,
        "sortBy": "relevance",
        "includeDescription": False,
        "maxItems": 100,
    }

    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    print(f"Fetched {len(items)} fast-growing companies (status={run['status']}).")

    fields = [
        "company",
        "companyDomain",
        "ats",
        "companyOpenJobsCount",
        "companyNewJobs7d",
        "companyHiringVelocity7d",
        "title",
        "location",
        "workplaceType",
        "salaryAnnualMin",
        "salaryAnnualMax",
        "salaryCurrency",
        "url",
    ]
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(items)
    print(f"Wrote {OUT_CSV}")


if __name__ == "__main__":
    main()
