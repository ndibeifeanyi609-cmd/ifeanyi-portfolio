"""CSV data-processing tests using synthetic temporary files."""

from decimal import Decimal

import pytest

from csv_report import summarize_sales_csv


def write_csv(tmp_path, content):
    path = tmp_path / "sales.csv"
    path.write_text(content, encoding="utf-8")
    return path


def test_summarizes_valid_rows_and_groups_categories(tmp_path):
    path = write_csv(
        tmp_path,
        "category,amount\nFood,12.50\nTravel,7.25\nFood,2.25\n",
    )

    result = summarize_sales_csv(path)

    assert result == {
        "row_count": 3,
        "total": Decimal("22.00"),
        "category_totals": {
            "Food": Decimal("14.75"),
            "Travel": Decimal("7.25"),
        },
    }


def test_trims_category_whitespace(tmp_path):
    path = write_csv(tmp_path, "category,amount\n Food ,3.00\n")

    result = summarize_sales_csv(path)

    assert result["category_totals"] == {"Food": Decimal("3.00")}


def test_accepts_zero_amount(tmp_path):
    path = write_csv(tmp_path, "category,amount\nFood,0\n")

    assert summarize_sales_csv(path)["total"] == Decimal("0")


@pytest.mark.parametrize(
    ("content", "message"),
    [
        ("category\nFood\n", "category and amount columns"),
        ("category,amount\n,4\n", "Row 2: category is required"),
        ("category,amount\nFood,abc\n", "Row 2: amount must be a valid number"),
        ("category,amount\nFood,-1\n", "finite non-negative number"),
        ("category,amount\nFood,NaN\n", "finite non-negative number"),
        ("category,amount\nFood,Infinity\n", "finite non-negative number"),
    ],
)
def test_rejects_invalid_csv_data(tmp_path, content, message):
    path = write_csv(tmp_path, content)

    with pytest.raises(ValueError, match=message):
        summarize_sales_csv(path)


def test_rejects_duplicate_column_headers(tmp_path):
    path = write_csv(
        tmp_path,
        "category,amount,amount\nFood,10,99\n",
    )

    with pytest.raises(ValueError, match="duplicate column headers"):
        summarize_sales_csv(path)


def test_empty_csv_with_headers_returns_empty_summary(tmp_path):
    path = write_csv(tmp_path, "category,amount\n")

    assert summarize_sales_csv(path) == {
        "row_count": 0,
        "total": Decimal("0"),
        "category_totals": {},
    }


def test_missing_file_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        summarize_sales_csv(tmp_path / "missing.csv")
