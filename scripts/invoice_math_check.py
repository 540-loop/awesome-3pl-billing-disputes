#!/usr/bin/env python3
"""
Zero-dependency sanity checker for 3PL CSV invoice exports.

Checks two invoice-only error patterns that require no contract file:
1. Line-item arithmetic mismatch: |billed_amount - (quantity * unit_rate)| > $0.01
2. Same-order duplicate fee: identical (order_id, fee_name) appearing multiple times

Usage:
    python3 scripts/invoice_math_check.py scripts/sample-invoice.csv
"""

from __future__ import annotations

import csv
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

TOLERANCE = Decimal("0.01")


def parse_decimal(raw: str) -> Decimal | None:
    cleaned = raw.strip().replace("$", "").replace(",", "")
    if not cleaned:
        return None
    try:
        return Decimal(cleaned)
    except InvalidOperation:
        return None


def audit_csv(csv_path: Path) -> int:
    findings = 0
    seen_order_fees: dict[tuple[str, str], list[tuple[str, Decimal]]] = defaultdict(list)

    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"line_id", "fee_name", "quantity", "unit_rate", "billed_amount"}
        if reader.fieldnames is None or not required.issubset(set(reader.fieldnames)):
            missing = sorted(required - set(reader.fieldnames or []))
            print(f"Error: CSV is missing required columns: {', '.join(missing)}", file=sys.stderr)
            return 2

        for row_num, row in enumerate(reader, start=2):
            line_id = (row.get("line_id") or f"row-{row_num}").strip()
            order_id = (row.get("order_id") or "").strip()
            fee_name = (row.get("fee_name") or "").strip()

            qty = parse_decimal(row.get("quantity", ""))
            rate = parse_decimal(row.get("unit_rate", ""))
            billed = parse_decimal(row.get("billed_amount", ""))

            if qty is not None and rate is not None and billed is not None:
                expected = (qty * rate).quantize(Decimal("0.01"))
                diff = billed - expected
                if diff > TOLERANCE:
                    findings += 1
                    print(
                        f"[MATH] Line {line_id} ({fee_name}): "
                        f"{qty} x {rate} = {expected:.2f}, but billed {billed:.2f} (+{diff:.2f} overcharge)"
                    )

            if order_id and fee_name and billed is not None:
                seen_order_fees[(order_id, fee_name)].append((line_id, billed))

    for (order_id, fee_name), entries in seen_order_fees.items():
        if len(entries) > 1:
            findings += 1
            lines = ", ".join(lid for lid, _ in entries)
            duplicate_overage = sum((amt for _, amt in entries[1:]), Decimal("0.00"))
            print(
                f"[DUP] Order {order_id} billed {len(entries)}x for '{fee_name}' "
                f"(lines: {lines}; repeat amount: {duplicate_overage:.2f})"
            )

    if findings == 0:
        print("OK: No arithmetic mismatches or same-order duplicate fees detected.")
    else:
        print(f"\nFound {findings} invoice-level discrepancy item(s) to investigate.")
    return 0


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/invoice_math_check.py <invoice.csv>", file=sys.stderr)
        return 1
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1
    return audit_csv(path)


if __name__ == "__main__":
    raise SystemExit(main())
