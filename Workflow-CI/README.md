# Workflow-CI — `mbisri18`

Folder ini berisi implementasi Kriteria 3 dengan target level **Skilled**.

## Struktur

```text
Workflow-CI
├── .github/workflows/retrain.yml
└── MLProject
    ├── MLProject
    ├── conda.yaml
    ├── modelling.py
    └── data_preprocessing
        └── telco_churn_preprocessed.csv
```

## Cara Kerja

GitHub Actions dijalankan ketika:

- Ada perubahan pada `MLProject/` atau workflow.
- Workflow dijalankan secara manual melalui **Actions → Retrain Telco Churn Model → Run workflow**.

Workflow menginstal dependency, menjalankan MLflow Project, dan mengunggah database MLflow serta artefak sebagai GitHub Actions artifact.

## Jalankan Lokal

```powershell
cd Workflow-CI
python -m pip install mlflow pandas scikit-learn matplotlib
mlflow run ./MLProject --env-manager=local -P data_path=data_preprocessing/telco_churn_preprocessed.csv
```

Untuk bukti submission, buka tab **Actions** dan ambil screenshot hasil workflow berstatus `Success`.
