#!/usr/bin/env python3
"""Write the one-cell live pivot formula entry to /output/entry.txt.

The formula is a Google Sheets QUERY that groups raw Region|Status|Amount
rows by region and status, summing amounts and counting orders, sorted
alphabetically, with labelled headers. It spills from one cell and
rebuilds itself when new rows are pasted under the old data, replacing
a manually refreshed pivot table or a SUMIFS grid over every
Region x Status pair.

Before writing, main() replays the grouping on the example table in
plain Python and asserts the spilled rows match the entry exactly, so
the example is verified, not just asserted in prose.
"""

import os
from collections import defaultdict

ENTRY = """ONE-CELL LIVE PIVOT (Google Sheets)
A:C = Region|Status|Amount from row 2. Paste in E1:
=QUERY(A2:C,"select A,B,sum(C),count(A) where A is not null group by A,B order by A,B label A 'Region',B 'Status',sum(C) 'Total',count(A) 'Orders'",0)
Input A2:C7:
North|Paid|120  North|Paid|80  North|Open|50
South|Paid|200  South|Open|30  South|Paid|20
Spills E1:H5:
Region|Status|Total|Orders
North|Open|50|1
North|Paid|200|2
South|Open|30|1
South|Paid|220|2
When: recurring reports from a raw dump. Paste new rows under the old; it rebuilds itself - no pivot refresh, no SUMIFS grid over every Region x Status pair, no category missed.
Checklist:
- Text amounts ("$120") are skipped by sum: plain numbers, currency-format after.
- "Paid"/"paid"/"Paid " = 3 groups: trim spaces, fix case at source.
- Blank-Region rows drop out: check for missing regions first.
- Row-2 start + ,0) excludes header; keep E:H empty or #REF!.
- Semicolon locale: swap commas outside quotes to ;; inside stay.
"""

# The example input rows (A2:C7) and the spill the formula returns.
EXAMPLE_ROWS = [
    ("North", "Paid", 120),
    ("North", "Paid", 80),
    ("North", "Open", 50),
    ("South", "Paid", 200),
    ("South", "Open", 30),
    ("South", "Paid", 20),
]
EXPECTED_SPILL = [
    "Region|Status|Total|Orders",
    "North|Open|50|1",
    "North|Paid|200|2",
    "South|Open|30|1",
    "South|Paid|220|2",
]


def replay_query(rows):
    """Emulate: select A,B,sum(C),count(A) where A is not null
    group by A,B order by A,B, with the entry's labels."""
    totals = defaultdict(int)
    counts = defaultdict(int)
    for region, status, amount in rows:
        if region is None or region == "":
            continue  # where A is not null
        totals[(region, status)] += amount
        counts[(region, status)] += 1
    lines = ["Region|Status|Total|Orders"]
    for region, status in sorted(totals):
        lines.append(
            f"{region}|{status}|{totals[(region, status)]}|{counts[(region, status)]}"
        )
    return lines


def main() -> None:
    assert replay_query(EXAMPLE_ROWS) == EXPECTED_SPILL, "example spill mismatch"
    for line in EXPECTED_SPILL:
        assert line in ENTRY, f"missing spill line: {line}"
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY, end="")
    print(f"[{len(ENTRY)} characters; example spill verified]")


if __name__ == "__main__":
    main()
