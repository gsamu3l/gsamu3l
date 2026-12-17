"""Estimate storage runway from two observations at a fixed capacity."""
import argparse
import csv
from decimal import Decimal, InvalidOperation, ROUND_FLOOR
import sys


def estimate(row, horizon=48):
    name = row["volume"].strip()
    values = [Decimal(row[key]) for key in
              ("capacity_gib", "previous_gib", "current_gib", "elapsed_hours")]
    if not name or not all(v.is_finite() for v in values):
        raise ValueError("expected a name and finite measurements")
    capacity, previous, current, hours = values
    if not (capacity > 0 and hours > 0 and 0 <= previous <= capacity
            and 0 <= current <= capacity):
        raise ValueError("check capacity, used storage and elapsed time")
    if current == capacity:
        return name, "FULL", "0 h"
    if current <= previous:
        return name, "NO GROWTH", "unknown"
    remaining = (capacity - current) * hours / (current - previous)
    status = "REVIEW" if remaining <= horizon else "OK"
    return name, status, f"{remaining.quantize(Decimal('0.1'), rounding=ROUND_FLOOR)} h"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("--horizon", type=int, default=48, help="review window in hours")
    args = parser.parse_args()
    if args.horizon <= 0:
        parser.error("horizon must be positive")
    try:
        with open(args.csv_file, newline="", encoding="utf-8-sig") as file:
            results = [estimate(row, args.horizon) for row in csv.DictReader(file, strict=True)]
        if not results:
            parser.error("expected a header and at least one observation")
    except (OSError, ValueError, InvalidOperation, KeyError, TypeError, AttributeError, csv.Error) as exc:
        parser.error(f"cannot process observations ({exc})")
    for result in results:
        print(" | ".join(result))
    return int(any(status in ("FULL", "REVIEW") for _, status, _ in results))


if __name__ == "__main__":
    sys.exit(main())
