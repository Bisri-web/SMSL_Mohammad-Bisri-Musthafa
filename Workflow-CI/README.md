# Workflow-CI — mbisri18

This folder is the standalone CI repository layout. The MLflow Project is in `MLProject/`; the action in `.github/workflows/retrain.yml` runs on manual dispatch or pushes to the project and uploads its local MLflow tracking database and artifacts as a workflow artifact.

For local validation from this directory (after installing MLflow and dataset dependencies):

```powershell
$env:MLFLOW_TRACKING_URI = 'sqlite:///mlflow.db'
$env:MPLBACKEND = 'Agg'
mlflow run ./MLProject --experiment-name Telco-Customer-Churn-CI --env-manager=local -P data_path=MLProject/data_preprocessing/telco_churn_preprocessed.csv
```

This was validated locally with a successful MLflow Project run. To submit, publish this folder as its own GitHub repository and run the Actions workflow; the actual Actions run screenshot/link must be captured from GitHub after publication.
