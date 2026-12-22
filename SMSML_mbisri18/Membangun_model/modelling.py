"""Baseline churn classifier with MLflow autologging (Kriteria 2 - Basic baseline)."""
import argparse
from pathlib import Path

import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split


def main(data_path: str, tracking_uri: str | None = None) -> None:
    if tracking_uri:
        mlflow.set_tracking_uri(tracking_uri)
    mlflow.set_experiment("Telco-Customer-Churn-mbisri18")
    mlflow.sklearn.autolog(log_input_examples=True, log_model_signatures=True)

    data = pd.read_csv(data_path)
    X = data.drop(columns=["Churn"])
    y = data["Churn"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    with mlflow.start_run(run_name="random-forest-baseline"):
        model = RandomForestClassifier(n_estimators=150, random_state=42, class_weight="balanced")
        model.fit(X_train, y_train)
        print(f"Baseline accuracy: {model.score(X_test, y_test):.4f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data_preprocessing/telco_churn_preprocessed.csv")
    parser.add_argument("--tracking-uri", default=None)
    args = parser.parse_args()
    main(args.data, args.tracking_uri)
