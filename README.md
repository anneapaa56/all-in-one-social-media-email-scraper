<div align="center">

# All In One Social Media Email Scraper

**A Python wrapper that runs the Apify Actor, retrieves its default dataset, and exports the results to a JSON file.**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Apify](https://img.shields.io/badge/Powered%20by-Apify-00C4B3?logo=apify&logoColor=white)
![Output](https://img.shields.io/badge/Output-JSON-brightgreen)

</div>

## Overview

This project provides a small Python interface for the [bhansalisoft/all-in-one-social-media-email-scraper](https://apify.com/bhansalisoft/all-in-one-social-media-email-scraper) Apify Actor. Supply the Actor input as a JSON object. The wrapper starts the Actor, waits for it to finish, retrieves the default dataset, and saves the returned records to a local JSON file.

### Features

- Run the [bhansalisoft/all-in-one-social-media-email-scraper](https://apify.com/bhansalisoft/all-in-one-social-media-email-scraper) Apify Actor.
- Pass Actor-specific parameters through an input JSON file without changing the wrapper.
- Wait for the Actor run to finish.
- Retrieve all available items from the default dataset.
- Export results as formatted UTF-8 JSON.
- Use from the command line or import the Python class into another project.

## Requirements

- Python 3.9 or later
- An Apify account and API token
- Access to the `bhansalisoft/all-in-one-social-media-email-scraper` Actor

## Installation

```bash
pip install -r requirements.txt
```

## Configure your Apify API token

Do not commit your token to source control.

**Windows Command Prompt**

```cmd
set APIFY_API_TOKEN=YOUR_APIFY_API_TOKEN
```

**Windows PowerShell**

```powershell
$env:APIFY_API_TOKEN="YOUR_APIFY_API_TOKEN"
```

**Linux / macOS**

```bash
export APIFY_API_TOKEN="YOUR_APIFY_API_TOKEN"
```

## Usage

Create an `actor_input.json` file using the exact input fields and value types documented on the Actor page. For example, the file must contain a JSON object:

```json
{
  "replace_with_actor_input_field": "replace_with_value"
}
```

The example above is a placeholder, not a confirmed Actor input schema. Replace it with the Actor's actual required input fields.

Run the wrapper:

```bash
python all_in_one_social_media_email_scraper.py --input actor_input.json --output results.json
```

Optional token argument (environment variable is preferred):

```bash
python all_in_one_social_media_email_scraper.py --input actor_input.json --output results.json --token YOUR_APIFY_API_TOKEN
```

### Command-line parameters

| Parameter | Required | Default | Description |
|---|---:|---|---|
| `--input` | Yes | — | Path to a JSON file containing the Actor input object. |
| `--output` | No | `results.json` | Destination JSON file. |
| `--token` | No | `APIFY_API_TOKEN` | Apify API token. |

## Use as a Python module

```python
import os
from all_in_one_social_media_email_scraper import ActorDatasetScraper

scraper = ActorDatasetScraper(os.environ["APIFY_API_TOKEN"])
result = scraper.scrape(
    actor_input={"replace_with_actor_input_field": "replace_with_value"},
    output_file="results.json"
)
print("Success:", result["success"])
print("Records:", result["total_records"])
print("JSON file:", result["output_file"])
```

Replace the placeholder input with the Actor's documented input object.

## Actor input

The wrapper forwards the JSON object from `--input` unchanged as the Actor's `run_input`. It does not validate, rename, or invent Actor-specific fields. Refer to the [Actor API page](https://apify.com/bhansalisoft/all-in-one-social-media-email-scraper/api/python) for the current schema.

## JSON output

The output file contains the records returned by the Actor's default dataset. The wrapper preserves the returned fields and does not impose a fixed record schema.

## Return value

When called as a Python function, `scrape()` returns a dictionary containing `success`, `actor_id`, `run_id`, `dataset_id`, `total_records`, `output_file`, and `data`.

## How it works

1. Read the API token from the environment or constructor argument.
2. Load the Actor input JSON object.
3. Start the Actor and wait for completion.
4. Retrieve the default dataset items.
5. Save all retrieved items to the requested JSON file.

## Troubleshooting

**Missing API token:** Set `APIFY_API_TOKEN` or pass `--token`.

**Actor run failed:** Review the run status, logs, and input validation messages in the [Apify Console](https://console.apify.com/).

**Invalid input:** Check the Actor API page and ensure required fields and types match its current input schema.

**Empty JSON output:** An empty array means the default dataset returned no items; inspect the Actor run logs and input.

**Permission error:** Confirm your account can access the Actor and that the API token is valid.

## Responsible use

Use the Actor only for lawful purposes and data you are authorized to access. Respect platform terms, privacy and data-protection requirements, and applicable rate limits. Protect personal data and credentials.

## Apify Actor

[bhansalisoft/all-in-one-social-media-email-scraper](https://apify.com/bhansalisoft/all-in-one-social-media-email-scraper)

Refer to the Actor page for its current input options, output fields, pricing, and usage limits.

## License

Add the license that applies to this repository.
