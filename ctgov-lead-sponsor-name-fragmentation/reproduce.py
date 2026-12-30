#!/usr/bin/env python3
"""Lead-sponsor name fragmentation census, ClinicalTrials.gov API v2.

One command, from this directory:

    python3 reproduce.py

Aggregates only. Prints JSON to standard output and writes no files;
it never overwrites the committed aggregates.json.

How the counts are obtained:
- The stats fieldValues endpoint gives exact-name study counts for the
  top lead-sponsor name values, plus the distinct-name count and the
  missing count.
- Essie AREA[LeadSponsorName]"X" queries give search-term-expansion SEARCH
  counts for X. A search count is not an exact-name count when X is a
  substring of longer names, and it can mix distinct entities that
  share the term.

The registry is live and changes daily, so a rerun after the frozen
2026-12-30 snapshot is expected to drift from aggregates.json. Drift
is reported by comparing this output with aggregates.json; it is not
treated as failure and does not change the frozen snapshot.

Scope: this script reproduces the census aggregates and the named
clusters. Era bands, the Merck collision split, the within-2024
control, and hand coding are frozen in aggregates_deepen.json and
HAND.md and are not regenerated here.

Requirements: Python 3 and network access. Standard library only.
"""

import json
import urllib.parse
import urllib.request

API_BASE = "https://clinicaltrials.gov/api/v2"

# Exact name strings per headline cluster. Each cluster total is a
# lower bound for an analyst-chosen rollup (same-entity variants,
# subsidiary rollup, or historical strings -- see README.md), never a
# registry claim.
CLUSTERS = {
    "Novartis": ["Novartis Pharmaceuticals", "Novartis"],
    "Roche_group": ["Hoffmann-La Roche", "Genentech, Inc."],
    "Pfizer_historical": [
        "Pfizer",
        "Wyeth is now a wholly owned subsidiary of Pfizer",
        "Pfizer's Upjohn has merged with Mylan to form Viatris Inc.",
    ],
    "JnJ": [
        "Janssen Research & Development, LLC",
        "Johnson & Johnson Pharmaceutical Research & Development, L.L.C.",
    ],
    "Vanderbilt": [
        "Vanderbilt University Medical Center",
        "Vanderbilt University",
    ],
}

# Terms for Essie search counts (term expansion, not exact counts).
SEARCH_TERMS = [
    "Novartis",
    "Pfizer",
    "Merck",
    "Sanofi",
    "Astellas",
    "Janssen",
    "AbbVie",
    "GSK",
    "AstraZeneca",
    "GlaxoSmithKline",
    "Bayer",
    "Boehringer Ingelheim",
    "Vanderbilt University",
]


def get_json(url):
    with urllib.request.urlopen(url, timeout=120) as response:
        return json.load(response)


def search_count(term):
    """Essie search-term-expansion count for a lead-sponsor term."""
    query = 'AREA[LeadSponsorName]"{}"'.format(term)
    url = (
        API_BASE
        + "/studies?format=json&pageSize=1&countTotal=true&filter.advanced="
        + urllib.parse.quote(query)
    )
    return get_json(url)["totalCount"]


def main():
    stats = get_json(
        API_BASE
        + "/stats/fieldValues?fields=LeadSponsorName,LeadSponsorClass,OrgClass"
    )[0]

    exact = {t["value"]: t["studiesCount"] for t in stats["topValues"]}

    clusters = {}
    for name, fragments in CLUSTERS.items():
        counts = {}
        for fragment in fragments:
            if fragment not in exact:
                raise SystemExit(
                    "named fragment absent from exact-name census: " + fragment)
            counts[fragment] = exact[fragment]
        present = list(counts.values())
        clusters[name] = {
            "fragments": counts,
            "cluster_total_lower_bound": sum(present) if present else None,
            "largest_fragment_share": (
                round(max(present) / sum(present), 4) if present else None
            ),
        }

    out = {
        "unique_lead_sponsor_names": stats["uniqueValuesCount"],
        "missing": stats["missingStudiesCount"],
        "top_exact_names": stats["topValues"][:60],
        "essie_search_counts": {
            term: search_count(term) for term in SEARCH_TERMS
        },
        "clusters_exact_lower_bound": clusters,
    }
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
