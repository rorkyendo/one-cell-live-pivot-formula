# One Spreadsheet Formula That Saves an Hour — One-Cell Live Pivot

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rorkyendo/one-cell-live-pivot-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rorkyendo/one-cell-live-pivot-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
"One Spreadsheet Formula That Saves an Hour": a single Google Sheets
`QUERY` formula that turns a raw Region|Status|Amount dump into a live
pivot summary — totals and order counts per region and status, sorted,
with headers — spilling from one cell. Paste new rows under the old
data and the summary rebuilds itself: no pivot-table refresh, no
SUMIFS grid dragged across every Region × Status pair, and a brand-new
category appears on its own instead of being silently missed.

## The formula

Raw data in `A:C` (Region|Status|Amount) from row 2; paste in `E1`:

```text
=QUERY(A2:C,"select A,B,sum(C),count(A) where A is not null group by A,B order by A,B label A 'Region',B 'Status',sum(C) 'Total',count(A) 'Orders'",0)
```

Example input `A2:C7` — North|Paid|120, North|Paid|80, North|Open|50,
South|Paid|200, South|Open|30, South|Paid|20 — spills `E1:H5`:

| Region | Status | Total | Orders |
|---|---|---:|---:|
| North | Open | 50 | 1 |
| North | Paid | 200 | 2 |
| South | Open | 30 | 1 |
| South | Paid | 220 | 2 |

The submitted entry text (formula, example table, when-to-use line and
error checklist, under the 1000-character gate) is written by `main.py`
to `/output/entry.txt`. The checklist covers text amounts skipped by
`sum`, case/space variants splitting groups, blank-region rows
dropping out, header exclusion and `#REF!` spill collisions, and
semicolon locales.

## Run / verify

```sh
python3 -P -s main.py          # verifies the example spill, writes /output/entry.txt
python3 -P -s test_formula.py  # replays the QUERY grouping on the example + edge cases
```

No dependencies; Python 3.13 standard library only. `main.py` replays
the grouping in plain Python and asserts the spilled rows match the
entry before writing, and `test_formula.py` additionally checks total
reconciliation, blank-region dropping, case/space group splitting, and
a new category appearing in sorted position.

## License

MIT — see `LICENSE`.
