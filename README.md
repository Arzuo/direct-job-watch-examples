# Direct Job Watch · ATS job search examples

Search employer career pages across 70 applicant tracking systems, including Workday, Greenhouse, Lever and Ashby. These examples use [Direct Job Watch on Apify](https://apify.com/arzuoz/direct-job-watch-v5?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides). They preview counts and up to three sample listings without exporting paid rows.

[Build a free preview](https://direct-job-watch.arzuoz.chatgpt.site/) · [n8n setup](https://direct-job-watch.arzuoz.chatgpt.site/n8n) · [AI agent setup](https://direct-job-watch.arzuoz.chatgpt.site/agents)

[Ten ready-made searches](https://apify.com/arzuoz/direct-job-watch-v5/examples?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) · [API reference](https://apify.com/arzuoz/direct-job-watch-v5/api) · [Input fields](https://apify.com/arzuoz/direct-job-watch-v5/input-schema)

## Preview in under a minute

Open the Actor on Apify, select Input → JSON, paste this example and start a run. You need an Apify account. Read the **Log** or the **SUMMARY** record in the run’s key-value store. An empty dataset is expected in preview mode.

```json
{
  "jobTitle": "software engineer",
  "jobCountry": "US",
  "exportJobs": false,
  "maxItems": 3
}
```

| Field | What it tells you |
| --- | --- |
| `asOf` | Timestamp of the index snapshot |
| `totalResults` | Positions matching the search |
| `matchingLinks` | Matching URLs, which may outnumber distinct positions |
| `samples` | Up to three titles, companies, locations and sources |

## Pick a search

[Download all ten preview inputs](search-examples.json). Use a single entry's **input** object. The public Apify examples below default to a paid five-result export. Turn **Export jobs** off before starting if you want a free preview.

| Search | Example filter |
| --- | --- |
| [Workday](https://apify.com/arzuoz/direct-job-watch-v5/examples/search-workday-jobs-across-employer-career-sites?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) | `{"jobPlatform": "workday"}` |
| [Greenhouse](https://apify.com/arzuoz/direct-job-watch-v5/examples/find-greenhouse-jobs-with-direct-application-links?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) | `{"jobPlatform": "greenhouse"}` |
| [Lever](https://apify.com/arzuoz/direct-job-watch-v5/examples/search-lever-job-postings-by-company-and-title?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) | `{"jobPlatform": "lever"}` |
| [Ashby](https://apify.com/arzuoz/direct-job-watch-v5/examples/find-ashby-jobs-across-company-career-pages?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) | `{"jobPlatform": "ashby"}` |
| [Remote jobs](https://apify.com/arzuoz/direct-job-watch-v5/examples/find-remote-jobs-across-70-ats-sources?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) | `{"jobWorkplace": "remote"}` |
| [High-paying jobs](https://apify.com/arzuoz/direct-job-watch-v5/examples/find-jobs-paying-at-least-150-000-a-year?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) | `{"salaryFloor": 150000}` |
| [AI and machine learning](https://apify.com/arzuoz/direct-job-watch-v5/examples/find-ai-and-machine-learning-jobs-by-title?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) | `{"aiRoles": true}` |
| [Software engineering](https://apify.com/arzuoz/direct-job-watch-v5/examples/search-software-engineer-jobs-across-career-sites?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) | `{"jobTitle": "software engineer"}` |
| [Last 24 hours](https://apify.com/arzuoz/direct-job-watch-v5/examples/find-new-jobs-posted-in-the-last-24-hours?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) | `{"days": 1}` |
| [Company hiring](https://apify.com/arzuoz/direct-job-watch-v5/examples/track-company-hiring-and-changes-to-job-postings?utm_source=github&utm_medium=referral&utm_campaign=job_search_guides) | `{"jobCompany": "Microsoft"}` |

## Python

[preview.py](preview.py) requires Python 3.9+ and no external packages. Inspect the input offline first.

```sh
python3 preview.py --country GB --title "data engineer" --remote --dry-run
```

For a live preview, make your own scoped Apify token available as `APIFY_TOKEN` using a local secret manager, then remove `--dry-run`. Never commit credentials or put them in a query string.

## Import the n8n workflow

1. Download [direct-job-watch-n8n.json](direct-job-watch-n8n.json) and import the JSON into n8n.
2. In **Choose job title and country**, enter the job title and two-letter country code.
3. In **Preview jobs on Apify**, select a Header Auth credential. The header name is `Authorization` and the value is `Bearer <YOUR_APIFY_TOKEN>`. Store this only in n8n Credentials.
4. Execute manually and inspect the final node for the count and samples. The workflow contains no schedule and no personal credentials.

## Connect an AI agent

Use the [MCP configuration](mcp.json) with an OAuth-capable remote MCP client or add this server URL manually.

```text
https://mcp.apify.com?tools=arzuoz/direct-job-watch-v5
```

Sign in on Apify. [Read the agent instructions](direct-job-watch/SKILL.md) and try this prompt.

> Preview remote software engineer jobs in the US with arzuoz/direct-job-watch-v5. Set exportJobs to false and maxItems to 3. Read SUMMARY and show the snapshot date, number of positions and up to three sample employers. Do not export or schedule anything.

## Pricing and coverage

Previews have no result charge. Paid exports cost $0.0007 per row, or $0.70 for 1,000 rows. Five rows cost $0.0035. No start fee. A run returns at most 500 rows. To skip unchanged rows, reuse the previous successful export’s key-value store ID as `previousStoreId` with identical filters.

The index uses Stapply data. Source dates, work arrangements and pay can be missing. Always check the employer's page for current availability. A missing result does not establish a closure.

[Pricing](https://apify.com/arzuoz/direct-job-watch-v5/pricing) · [Issues and support](https://apify.com/arzuoz/direct-job-watch-v5/issues) · [Apify MCP documentation](https://docs.apify.com/mcp)
