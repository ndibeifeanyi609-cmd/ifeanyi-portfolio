"""CSV sales-summary utility using synthetic data for QA practice."""

import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path


def summarize_sales_csv(path):
    """Return row count, total amount and category totals from a CSV file.

    Required columns: category, amount. Amounts must be non-negative decimals.
    Raises ValueError with a row reference when input data is invalid.
    """
    category_totals = {}
    row_count = 0
    total = Decimal("0")

    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError("CSV must not contain duplicate column headers")

        required = {"category", "amount"}
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise ValueError("CSV must contain category and amount columns")

        for row_number, row in enumerate(reader, start=2):
            category = (row.get("category") or "").strip()
            raw_amount = (row.get("amount") or "").strip()
            if not category:
                raise ValueError(f"Row {row_number}: category is required")
            try:
                amount = Decimal(raw_amount)
            except (InvalidOperation, ValueError):
                raise ValueError(f"Row {row_number}: amount must be a valid number")
            if not amount.is_finite() or amount < 0:
                raise ValueError(f"Row {row_number}: amount must be a finite non-negative number")

            category_totals[category] = category_totals.get(category, Decimal("0")) + amount
            total += amount
            row_count += 1

    return {
        "row_count": row_count,
        "total": total,
        "category_totals": category_totals,
    }
