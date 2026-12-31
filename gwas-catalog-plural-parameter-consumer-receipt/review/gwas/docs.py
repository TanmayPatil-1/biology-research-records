"""Check public EBI documentation literally, with a hash for each source."""

from urllib.request import Request, urlopen
from html.parser import HTMLParser
from hashlib import sha256
from pathlib import Path
import argparse, csv, re

BASE = "https://www.ebi.ac.uk/gwas/"
URLS = {
    "guide": BASE + "rest/api/v2/docs",
    "migration": BASE + "docs/news/rest-api-v2-migration-guide",
    "schema": BASE + "rest/api/v2/rest-api-doc.yaml",
}


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hide = False
        self.data = []

    def handle_starttag(self, tag, attrs):
        if tag in ("style", "script"):
            self.hide = True

    def handle_endtag(self, tag):
        if tag in ("style", "script"):
            self.hide = False

    def handle_data(self, data):
        if not self.hide:
            self.data.append(data)


def main(dest):
    rows = []
    for k, url in URLS.items():
        with urlopen(
            Request(url, headers={"User-Agent": "PublicDataQueryReview/1.0"}),
            timeout=45,
        ) as r:
            source = r.read()
            final = r.url
        s = source.decode()
        if k != "schema":
            parser = Text()
            parser.feed(s)
            s = " ".join(parser.data)
        else:
            assert s.startswith("openapi:")
        z = dict(
            kind=k,
            url=url,
            resolved=final,
            bytes=len(source),
            sha256=sha256(source).hexdigest(),
            plural=len(re.findall(r"\bshow_child_traits\b", s)),
            singular=len(re.findall(r"\bshow_child_trait\b", s)),
        )
        print(k, z["plural"], z["singular"])
        rows.append(z)
    with dest.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", required=True, type=Path)
    main(p.parse_args().out)
