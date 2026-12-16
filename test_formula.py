#!/usr/bin/env python3
"""Verify the entry's example by replaying the QUERY grouping semantics.

Covers the exact example table, the blank-region drop, case/space
sensitivity of grouping, and the 1000-character gate.
Run: python3 -P -s test_formula.py
"""

import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location(
    "entry_main", os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_example_spill_exact():
    assert mod.replay_query(mod.EXAMPLE_ROWS) == mod.EXPECTED_SPILL


def test_totals_reconcile():
    # Every input amount lands in exactly one group.
    spill = mod.replay_query(mod.EXAMPLE_ROWS)[1:]
    assert sum(int(r.split("|")[2]) for r in spill) == sum(
        a for _, _, a in mod.EXAMPLE_ROWS
    )
    assert sum(int(r.split("|")[3]) for r in spill) == len(mod.EXAMPLE_ROWS)


def test_blank_region_dropped():
    rows = mod.EXAMPLE_ROWS + [("", "Paid", 999), (None, "Paid", 999)]
    assert mod.replay_query(rows) == mod.EXPECTED_SPILL


def test_case_and_space_split_groups():
    rows = [("North", "Paid", 10), ("North", "paid", 10), ("North", "Paid ", 10)]
    assert len(mod.replay_query(rows)) == 1 + 3  # header + 3 groups


def test_new_category_appears_sorted():
    rows = mod.EXAMPLE_ROWS + [("East", "Paid", 5)]
    spill = mod.replay_query(rows)
    assert spill[1] == "East|Paid|5|1"


def test_gate_and_formula_present():
    assert 1 <= len(mod.ENTRY) <= 1000
    assert mod.ENTRY.count("=QUERY(") == 1
    for line in mod.EXPECTED_SPILL:
        assert line in mod.ENTRY


if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn()
            print(f"ok {name}")
    print("all tests passed")
