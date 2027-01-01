# One percentage, two different PLACES answers

In the 2024 CDC PLACES release, **5.8%** is both the age-adjusted estimate of adults without health insurance in Nassau County, NY, and the crude estimate for the village of Nassau, NY. The village is in Rensselaer County. Checking the number alone can reward a retrieval that got both the geography and the rate type wrong.

These eight public-data cases address the question in [GSA-TTS issue 29](https://github.com/GSA-TTS/cdc-places-mcp-server/issues/29). The examples are a standalone supplement. They do not change the project's scoring or report an evaluation of a model. AI assisted with case development, code and testing. No agency endorsement is implied.

| New York geography | Location ID | Survey year | Release | Crude | Age-adjusted |
|---|---|---:|---:|---:|---:|
| Nassau County | 36059 | 2022 | 2024 | 4.6% | **5.8%** |
| Nassau village | 3649506 | 2022 | 2024 | **5.8%** | 6.5% |
| Nassau County | 36059 | 2023 | 2025 | 6.0% | 6.4% |
| Nassau village | 3649506 | 2023 | 2025 | 5.2% | 5.3% |

Each pair asks about the same place, survey year and measure (ACCESS2, adults aged 18–64 without current health insurance). Only the requested age distribution changes. One prompt asks about the actual local age distribution. The other asks for a common age distribution. The two answers differ within every pair. The [CDC FAQ](https://www.cdc.gov/places/faqs/index.html) explains why age-adjusted estimates can help with comparisons.

## Run the checks

Open this folder in a checkout and use Python 3.11 or later. The default commands use only the standard library and the four saved [public extracts](inputs/).

~~~sh
python -B build.py
python -B -m unittest -v test_cases
~~~

The first command checks the [CDC source digests](sources.csv) and regenerates the three CSVs in memory for byte comparison. The second checks the matched pairs, all 64 reference and candidate combinations, missing fields and the 5.8% example. Use `python -B build.py --write` to rewrite the CSVs. The optional `--live` flag compares the saved fields with current CDC responses. [Earlier refresh results](live.txt) matched all rows, although subsequent requests sometimes returned HTTP 500.

## Use the cases

| File | Use |
|---|---|
| [expected.csv](expected.csv) | Expected value, rate type, geography level, location ID, survey and release years and measure |
| [mcp-data-check.csv](mcp-data-check.csv) | Same columns as the project's [MCP evaluation](https://github.com/GSA-TTS/cdc-places-mcp-server/blob/047efc1c7b2514b56045a6e056d69cc5d55d14b8/eval/mcp-data-check/questions.csv) |
| [phoenix.csv](phoenix.csv) | Same columns as the [Phoenix dataset](https://github.com/GSA-TTS/cdc-places-mcp-server/blob/047efc1c7b2514b56045a6e056d69cc5d55d14b8/eval/phoenix/datasets/places-eval-0/places-eval-0.csv) |

The two exports contain the same eight questions. Use one format per evaluation. The existing West Lafayette question asks for both rates. These pairs test whether a system can choose a single rate from the stated purpose.

Score the text answer for both estimate and rate type. Separately, where a normalized retrieval trace is available, compare its fields with `accepts` in [test_cases.py](test_cases.py). If the tool omits location ID, use the selected source row to verify it. Mark missing provenance as unverified. The CSV exports alone cannot check retrieval traces.

The cases were selected to expose a specific failure mode. They cannot quantify how frequently a tool or analyst makes this mistake. All data are public aggregate estimates. [Census place and county codes](https://www2.census.gov/geo/docs/reference/codes2020/national_place2020.txt) identify the jurisdictions.
