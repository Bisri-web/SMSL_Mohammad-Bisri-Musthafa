"""Preprocess the Telco Customer Churn dataset into a model-ready CSV."""
from pathlib import Path
import pandas as pd

TARGET = "Churn"


def preprocess_data(input_path: str | Path, output_path: str | Path | None = None) -> pd.DataFrame:
    """Clean raw records, encode categories, and optionally save the result."""
    data = pd.read_csv(input_path)
    data.columns = data.columns.str.strip()
    if TARGET not in data:
        raise ValueError(f"Required target column {TARGET!r} is missing")

    # TotalCharges contains whitespace-only values in the source dataset.
    if "TotalCharges" in data:
        data["TotalCharges"] = pd.to_numeric(data["TotalCharges"].astype(str).str.strip(), errors="coerce")
        data["TotalCharges"] = data["TotalCharges"].fillna(data["TotalCharges"].median())

    data = data.drop_duplicates()
    data = data.drop(columns=["customerID"], errors="ignore")
    data[TARGET] = data[TARGET].astype(str).str.strip().map({"No": 0, "Yes": 1})
    if data[TARGET].isna().any():
        raise ValueError("Churn contains values other than 'Yes' or 'No'")

    categorical = data.drop(columns=[TARGET]).select_dtypes(include=["object", "category"]).columns
    data = pd.get_dummies(data, columns=list(categorical), dtype=int)
    data = data.apply(pd.to_numeric, errors="raise")

    if output_path is not None:
        destination = Path(output_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        data.to_csv(destination, index=False)
    return data


if __name__ == "__main__":
    here = Path(__file__).resolve().parents[1]
    source = here / "data_raw" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
    destination = here / "preprocessing" / "telco_churn_preprocessed.csv"
    result = preprocess_data(source, destination)
    print(f"Saved {len(result):,} rows and {len(result.columns):,} columns to {destination}")
