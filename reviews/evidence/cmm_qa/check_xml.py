"""One-source arithmetic check for Mucalo et al. DOI 10.3390/healthcare10040722.

curl -fL https://pmc-oa-opendata.s3.amazonaws.com/PMC9027851.1/PMC9027851.1.xml -o article.xml
python check_xml.py article.xml

This checks preselected values from the retrospective reconstruction against
the paper. It does not infer formulas or independently validate model inputs.
"""
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
from hashlib import sha256
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

getcontext().prec = 50
getcontext().rounding = ROUND_HALF_UP
raw = Path(sys.argv[1]).read_bytes()
if sha256(raw).hexdigest() != "f7fde1a3862ff28325cecf5235d9141e8bf1ac6f8fe4f2ecb5184aca41c28c7d":
    raise ValueError("Use the pinned version of PMC9027851.1")


def number(cell):
    text = "".join(cell.itertext()).replace(",", "")
    m = re.search(r"[0-9]+(?:\.[0-9]+)?", text)
    if m:
        return D(m.group()) * (-1 if text.startswith(("−", "-")) else 1)


# Index the original source rows including headers, from zero.
t = {
    int(table.get("id")[-3:]): [[number(c) for c in row] for row in table.iter("tr")]
    for table in ET.fromstring(raw).iter("table-wrap")
}
exposure = [sum(row[1:4]) for row in t[2][14:16]]
# Rows alternate diabetes + CVD, then CVD. Use positive risk reductions.
risk = [row[-8] * row[-6] * D(".9") / 100000 for row in t[5][3:]]
prices = [row[-1] for row in t[6][1:]]
scales = list(map(D, ("1", "1.05", ".95", ".8", ".6")))
counts = [exposure[i % 2] * x for i, x in enumerate(risk)]
saving = sum(x * prices[i // 2] for i, x in enumerate(counts))
gross, service, event, total = [t[j][-1][-1] for j in range(9, 13)]
net = gross - service - saving
rows = [row[-1] for row in t[12][1:-1]]
quoted = gross - service - sum(x * prices[i // 2] for i, x in enumerate(rows))
displayed = [x for row in t[8][1:] for x in row[-5:]]
if [round(x * m, 5) for x in risk for m in scales] != displayed:
    raise ValueError("Table 8")
print("Table 8 matched all 60 rates")
print(f"Modeled avoided events {sum(counts):.2f}   Event savings EUR {saving:.2f}")
print(f"Net cost EUR {net:.2f}   Per patient-year EUR {net / sum(exposure):.2f}")
print(f"Table 12 group rows {sum(rows)}, grand total {total}. Net at Table 6 prices EUR {quoted:.2f}")
print(f"With fatal-MI rehabilitation EUR {net - sum(counts[4:6]) * t[6][3][2]:.2f}")
print(f"Published Tables 9–11 net from grand totals EUR {gross - service - event:.0f}")
for step in (1, -1):
    propagated = sum(
        (exposure[i % 2] + step * D("1.5"))
        * (row[-2] + step * D(".000005"))
        * (prices[i // 2] + step * D(".005"))
        for i, row in enumerate(t[5][3:])
    )
    print(f"Rounding bound on net EUR {gross - service - step - propagated:.2f}")

# Fixed, fitted service prices in 1/750 euro units and inferred tariff weights.
units = (7800, 14199, 35394, 6074, 40600, 90100, 15000, 12015)
service_unit = sum(r[2] / r[1] * u / 750 for r, u in zip(t[4][2:], units))
tariff = [D(8210) * w / 750 for w in (108 + 226, 179, 79, 79, 79, 79)]
unit_prices = [x + (1176 if i < 2 else 0) for i, x in enumerate(tariff)]
rates = risk.copy()
rates[3], rates[5] = risk[2], risk[4]


def replay(diabetes):
    differences, n = [], 0

    def compare(table, row, col, x, digits=0):
        nonlocal n
        n += 1
        if round(x, digits) != t[table][row][col]:
            differences.append((table, row, col, round(x, digits)))

    base = [D(diabetes), D("446494.35")]
    annual = [D("1.01")**y * t[2][12][y + 1] / 100 for y in range(3)]
    previous = 0
    for y, frac in enumerate(annual + [sum(annual)]):
        people = sum(base) * frac
        staff = people * 2 / 2904
        if y < 3:
            for k, size in enumerate([sum(base)] + base):
                compare(2, 9 + k, y + 1, size * D("1.01")**y)
                compare(2, 13 + k, y + 1, size * frac)
            training = (staff - previous) * 200
            previous = staff
            compare(3, 1, y - 3, staff)
            for row, pay in enumerate([staff * 28000 + training, training], 2):
                compare(3, row, y - 3, round(pay * D("7.5"), 0) / D("7.5"), 2)
        labor, drugs = staff * 28000, people * 77 * 365 / 750
        cost = labor + drugs
        for j, x in enumerate((labor, drugs, cost), 1):
            compare(9, j, y - 4, x)
        for j, (r, u) in enumerate(zip(t[4][2:], units), 1):
            compare(10, j, y - 4, 2 * people * r[2] * u / (750 * r[1]))
        service_eur = service_unit * people * 2
        compare(10, 9, y - 4, service_eur)
        qty = [frac * base[i % 2] * x for i, x in enumerate(rates)]
        eur = [x * unit_prices[i // 2] for i, x in enumerate(qty)]
        for table, values in ((11, eur), (12, qty)):
            for j, x in enumerate(values + [sum(values)], 1):
                compare(table, j, y - 4, x)
    for j, m in enumerate(scales, 1):
        value = cost - (service_eur + sum(eur)) * m
        compare(13, 1, j, value)
        compare(13, 2, j, value / people, 2 if j == 1 else 0)
    net = cost - service_eur - sum(eur)
    stress = net - D(".03") * sum(x * tariff[i // 2] for i, x in enumerate(qty))
    print(f"D {diabetes}   {n - len(differences)}/{n} matched   "
          f"Net EUR {net:.6f}   3% tariff rise EUR {stress:.2f}")
    return n, differences


primary = replay("204339.560")
control = replay("204339.562")
if primary != (189, []) or control != (189, [(13, 1, 1, D(92868))]):
    raise ValueError("Unexpected mismatch pattern")
