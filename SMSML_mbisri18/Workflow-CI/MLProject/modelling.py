"""MLflow Project training entry point, with autologging for CI retraining."""
import argparse
import matplotlib
matplotlib.use("Agg")
import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split


def main(data_path: str):
    # MLflow Project supplies MLFLOW_TRACKING_URI through its inherited environment.
    mlflow.set_experiment("Telco-Customer-Churn-CI")
    mlflow.sklearn.autolog(log_input_examples=True, log_model_signatures=True)
    df = pd.read_csv(data_path)
    X, y = df.drop(columns=["Churn"]), df["Churn"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    with mlflow.start_run(run_name="ci-random-forest"):
        model = RandomForestClassifier(n_estimators=150, random_state=42, class_weight="balanced")
        model.fit(X_train, y_train)
        print(f"CI test accuracy: {model.score(X_test, y_test):.4f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    args = parser.parse_args()
    main(args.data)
