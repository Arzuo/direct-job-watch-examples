"""Preview employer jobs via Apify. Python 3.9+, standard library only."""
import argparse
import json
import os
import sys
from urllib.request import build_opener, Request, HTTPRedirectHandler
from urllib.error import HTTPError, URLError

ENDPOINT = "https://api.apify.com/v2/actors/arzuoz~direct-job-watch-v5/run-sync?outputRecordKey=SUMMARY"

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title", default="software engineer")
    parser.add_argument("--country", default="US")
    parser.add_argument("--remote", action="store_true")
    parser.add_argument("--dry-run", action="store_true", help="Print JSON without contacting Apify")
    args = parser.parse_args()
    country = args.country.strip().upper()
    title = args.title.strip()
    if not (country.isascii() and country.isalpha() and len(country) == 2 and 0 < len(title) <= 90):
        parser.error("Supply a two-letter country and a title of 1 to 90 characters")
    data = {"jobTitle": title, "jobCountry": country, "exportJobs": False, "maxItems": 3}
    if args.remote:
        data["jobWorkplace"] = "remote"
    if args.dry_run:
        print(json.dumps(data, indent=2))
        return
    token = os.getenv("APIFY_TOKEN")
    if not token:
        sys.exit("Configure APIFY_TOKEN locally or use --dry-run.")
    request = Request(ENDPOINT, data=json.dumps(data).encode(), headers={
        "Authorization": "Bearer " + token, "Content-Type": "application/json"})
    try:
        with build_opener(NoRedirect).open(request, timeout=210) as response:
            result = json.load(response)
    except HTTPError as exc:
        sys.exit(f"Apify returned HTTP {exc.code}. Check the run in Console before retrying.")
    except (TimeoutError, URLError, ValueError):
        sys.exit("Could not read the preview. Check the last Apify run before retrying.")
    if not isinstance(result, dict) or result.get("previewOnly") is not True or result.get("delivered") != 0:
        sys.exit("Unexpected preview response. Inspect the run in Apify Console.")
    print(json.dumps({k:result.get(k) for k in ("asOf","totalResults","matchingLinks","samples")}, indent=2))

if __name__ == "__main__":
    main()
