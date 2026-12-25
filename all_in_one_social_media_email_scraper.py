#!/usr/bin/env python3
"""Run a configured Apify Actor and export its default dataset to JSON."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
from typing import Any
from apify_client import ApifyClient

ACTOR_ID = "bhansalisoft/all-in-one-social-media-email-scraper"

class ActorDatasetScraper:
    def __init__(self, token: str | None = None):
        self.token = token or os.getenv("APIFY_API_TOKEN")
        if not self.token:
            raise ValueError("Set APIFY_API_TOKEN or pass --token.")
        self.client = ApifyClient(self.token)

    def scrape(self, actor_input: dict[str, Any], output_file: str = "results.json") -> dict[str, Any]:
        run = self.client.actor(ACTOR_ID).call(run_input=actor_input)
        if not run:
            raise RuntimeError(f"Actor did not return a run: {ACTOR_ID}")
        dataset_id = run.get("defaultDatasetId")
        if not dataset_id:
            raise RuntimeError("Actor run did not return defaultDatasetId. Check the run in Apify Console.")
        items = list(self.client.dataset(dataset_id).iterate_items())
        output = Path(output_file).expanduser().resolve()
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
        return {"success": True, "actor_id": ACTOR_ID, "run_id": run.get("id"),
                "dataset_id": dataset_id, "total_records": len(items),
                "output_file": str(output), "data": items}

def main() -> int:
    parser = argparse.ArgumentParser(description=f"Run Apify Actor {ACTOR_ID} and export dataset JSON.")
    parser.add_argument("--input", required=True, help="Path to a JSON file containing the Actor input object.")
    parser.add_argument("--output", default="results.json", help="Output JSON filename (default: results.json).")
    parser.add_argument("--token", help="Apify API token; preferably use APIFY_API_TOKEN instead.")
    args = parser.parse_args()
    actor_input = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(actor_input, dict):
        parser.error("The input JSON root must be an object.")
    result = ActorDatasetScraper(args.token).scrape(actor_input, args.output)
    print(json.dumps({k: v for k, v in result.items() if k != "data"}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
