"""Hyperparameter tuning with manual MLflow metrics and useful artifacts."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, classification_report, confusion_matrix,
                             f1_score, precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import RandomizedSearchCV, train_test_split

METRICS = ("accuracy", "precision", "recall", "f1", "roc_auc")


def train(data_path: str, tracking_uri: str | None = None, output_dir: str = "artifacts") -> dict:
    if tracking_uri:
        mlflow.set_tracking_uri(tracking_uri)
    mlflow.set_experiment("Telco-Customer-Churn-mbisri18")
    data = pd.read_csv(data_path)
    X, y = data.drop(columns=["Churn"]), data["Churn"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    parameter_space = {
        "n_estimators": [100, 150, 200, 300],
        "max_depth": [None, 8, 12, 18],
        "min_samples_split": [2, 5, 10],
        "min_samples_leaf": [1, 2, 4],
        "max_features": ["sqrt", 0.7],
        "class_weight": ["balanced", "balanced_subsample"],
    }
    search = RandomizedSearchCV(
        RandomForestClassifier(random_state=42), parameter_space, n_iter=12,
        scoring="f1", cv=3, random_state=42, n_jobs=-1, refit=True
    )
    with mlflow.start_run(run_name="random-forest-randomized-search") as run:
        search.fit(X_train, y_train)
        model = search.best_estimator_
        predictions = model.predict(X_test)
        probabilities = model.predict_proba(X_test)[:, 1]
        scores = {
            "accuracy": accuracy_score(y_test, predictions),
            "precision": precision_score(y_test, predictions, zero_division=0),
            "recall": recall_score(y_test, predictions, zero_division=0),
            "f1": f1_score(y_test, predictions, zero_division=0),
            "roc_auc": roc_auc_score(y_test, probabilities),
        }
        mlflow.log_params(search.best_params_)
        mlflow.log_param("cv_f1_best", search.best_score_)
        mlflow.log_param("search_iterations", 12)
        mlflow.log_param("cv_folds", 3)
        mlflow.log_metrics(scores)
        mlflow.sklearn.log_model(
            model,
            artifact_path="model",
            input_example=X_train.head(3),
            # This trusted type is the sklearn tree storage used by our own RF fit.
            skops_trusted_types=["sklearn.tree._tree.Tree"],
        )

        artifact_dir = Path(output_dir)
        artifact_dir.mkdir(parents=True, exist_ok=True)
        model_path = artifact_dir / "model.joblib"
        import joblib
        joblib.dump(model, model_path)
        report_path = artifact_dir / "classification_report.json"
        report_path.write_text(json.dumps(classification_report(y_test, predictions, output_dict=True), indent=2))
        matrix_path = artifact_dir / "confusion_matrix.png"
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.imshow(confusion_matrix(y_test, predictions), cmap="Blues")
        ax.set(title="Telco Churn - Confusion Matrix", xlabel="Predicted", ylabel="Actual")
        for (i, j), value in __import__("numpy").ndenumerate(confusion_matrix(y_test, predictions)):
            ax.text(j, i, str(value), ha="center", va="center")
        fig.tight_layout()
        fig.savefig(matrix_path)
        plt.close(fig)
        mlflow.log_artifact(str(report_path), artifact_path="evaluation")
        mlflow.log_artifact(str(matrix_path), artifact_path="evaluation")
        mlflow.log_artifact(str(model_path), artifact_path="local_model_copy")
        print(f"Run {run.info.run_id}; best CV F1={search.best_score_:.4f}; test metrics={scores}")
        return scores


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data_preprocessing/telco_churn_preprocessed.csv")
    parser.add_argument("--tracking-uri", default=None)
    parser.add_argument("--output-dir", default="artifacts")
    args = parser.parse_args()
    train(args.data, args.tracking_uri, args.output_dir)
