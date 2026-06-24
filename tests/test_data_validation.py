from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "bank-full.csv"

REQUIRED_COLUMNS = {
    "age",
    "job",
    "marital",
    "education",
    "default",
    "balance",
    "housing",
    "loan",
    "contact",
    "day",
    "month",
    "duration",
    "campaign",
    "pdays",
    "previous",
    "poutcome",
    "y",
}


def load_data():
    return pd.read_csv(DATA_PATH, sep=";")


def test_data_file_exists():
    assert DATA_PATH.exists(), f"Missing dataset: {DATA_PATH}"


def test_required_columns_present():
    df = load_data()
    missing = REQUIRED_COLUMNS.difference(df.columns)
    assert not missing, f"Missing required columns: {sorted(missing)}"


def test_no_duplicate_rows():
    df = load_data()
    duplicate_count = int(df.duplicated().sum())
    assert duplicate_count == 0, f"Duplicate rows found: {duplicate_count}"


def test_target_values_are_valid():
    df = load_data()
    assert set(df["y"].unique()) == {"yes", "no"}


def test_dataset_has_expected_minimum_size():
    df = load_data()
    assert len(df) >= 45000
    assert len(df.columns) == 17


def test_unknown_category_rate_is_reported():
    df = load_data()
    unknown_rates = (
        df[["job", "education", "contact", "poutcome"]]
        .eq("unknown")
        .mean()
        .sort_values(ascending=False)
    )
    assert "poutcome" in unknown_rates.index
    print("\nUnknown category rates:")
    print((unknown_rates * 100).round(2).astype(str) + "%")


if __name__ == "__main__":
    checks = [
        test_data_file_exists,
        test_required_columns_present,
        test_no_duplicate_rows,
        test_target_values_are_valid,
        test_dataset_has_expected_minimum_size,
        test_unknown_category_rate_is_reported,
    ]

    for check in checks:
        check()
        print(f"PASS: {check.__name__}")

