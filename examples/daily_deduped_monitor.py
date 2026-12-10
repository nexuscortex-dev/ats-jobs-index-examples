"""Run a deduplicated daily job monitor using monitorName.
Previously delivered jobs are skipped inside SQL before billing, so you only pay for new listings.

Requires:
    pip install -r requirements.txt
    export APIFY_TOKEN="apify_api_..."
"""
import json
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "nexuscortex/ats-jobs-index"


def main():
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first.")

    client = ApifyClient(token)
    run_input = {
        "titleKeywords": ["AI Engineer", "ML Engineer", "LLM"],
        "countries": ["US", "GB", "DE"],
        "removeAgencies": True,
        "maxPerCompany": 2,
        "monitorName": "daily-ai-engineers",
        "maxItems": 100,
    }

    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    summary = client.key_value_store(run["defaultKeyValueStoreId"]).get_record("SUMMARY")
    print(f"New jobs delivered: {len(items)}")
    if summary and summary.get("value"):
        print("SUMMARY:", json.dumps(summary["value"], indent=2))


if __name__ == "__main__":
    main()
