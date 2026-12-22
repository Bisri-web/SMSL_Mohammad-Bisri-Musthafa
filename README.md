# SMSML — Mohammad Bisri Musthafa (`mbisri18`)

Repository ini merupakan submission SMSML untuk klasifikasi **Telco Customer Churn**. Tujuan proyek adalah melakukan preprocessing data, melatih dan melacak model dengan MLflow, menjalankan retraining melalui workflow CI, serta melakukan serving dan monitoring dengan Prometheus dan Grafana.

## Struktur Proyek

```text
SMSL_Mohammad-Bisri-Musthafa
├── Eksperimen_SML_mbisri18
│   ├── data_raw
│   └── preprocessing
├── Membangun_model
├── Workflow-CI
├── Monitoring dan Logging
├── Eksperimen_SML_mbisri18.txt
├── Workflow-CI.txt
└── SMSML_mbisri18.txt
```

## 1. Eksperimen dan Preprocessing

Notebook eksperimen dan skrip otomatisasi berada di:

- `Eksperimen_SML_mbisri18/preprocessing/Eksperimen_mbisri18.ipynb`
- `Eksperimen_SML_mbisri18/preprocessing/automate_mbisri18.py`

Dataset mentah berada di:

- `Eksperimen_SML_mbisri18/data_raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`

Dataset hasil preprocessing berada di:

- `Eksperimen_SML_mbisri18/preprocessing/telco_churn_preprocessed.csv`

Jalankan otomatisasi preprocessing:

```powershell
cd Eksperimen_SML_mbisri18/preprocessing
python automate_mbisri18.py
```

## 2. Pembangunan Model dan MLflow

Model dan skrip MLflow berada di `Membangun_model/`:

- `modelling.py`: baseline Random Forest dengan MLflow autolog.
- `modelling_tuning.py`: RandomizedSearchCV dengan manual logging.
- `artifacts/`: model dan artefak evaluasi.
- `screenshoot_dashboard.jpg`: screenshot MLflow dashboard.
- `screenshoot_artifak.jpg`: screenshot artefak MLflow.
- `requirements.txt`: dependency Python.

Instal dependency dan jalankan:

```powershell
cd Membangun_model
python -m pip install -r requirements.txt
python modelling.py --data data_preprocessing/telco_churn_preprocessed.csv
python modelling_tuning.py --data data_preprocessing/telco_churn_preprocessed.csv
```

Buka MLflow Tracking UI:

```powershell
mlflow ui --host 127.0.0.1 --port 5000
```

## 3. Workflow CI

Folder `Workflow-CI/MLProject/` berisi MLflow Project:

- `MLProject`
- `conda.yaml`
- `modelling.py`
- `data_preprocessing/telco_churn_preprocessed.csv`

Workflow GitHub Actions berada di `.github/workflows/retrain.yml`. Workflow dapat dijalankan secara otomatis ketika ada push atau secara manual dari menu **Actions → Retrain Telco Churn Model → Run workflow**.

## 4. Serving dan Monitoring

Folder `Monitoring dan Logging/` berisi:

- `7.inference.py`: Flask inference API.
- `2.prometheus.yml`: konfigurasi target Prometheus.
- `docker-compose.yml`: Prometheus dan Grafana.
- `grafana/dashboards/`: dashboard Grafana.
- `grafana/provisioning/alerting/`: alert rule Grafana.
- Folder `bukti_*`: screenshot bukti serving, Prometheus, Grafana, dan alerting.

Jalankan inference API:

```powershell
cd "Monitoring dan Logging"
python -m pip install -r requirements.txt
python 7.inference.py
```

Jalankan Prometheus dan Grafana:

```powershell
cd "Monitoring dan Logging"
docker compose up -d
```

Akses:

- Inference API: `http://localhost:8000`
- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3000`

## Bukti Submission

- MLflow: `Membangun_model/screenshoot_dashboard.jpg` dan `Membangun_model/screenshoot_artifak.jpg`
- Serving: `Monitoring dan Logging/1.bukti_serving/`
- Prometheus: `Monitoring dan Logging/4.bukti monitoring Prometheus/`
- Grafana: `Monitoring dan Logging/5.bukti monitoring Grafana/`
- Alerting: `Monitoring dan Logging/6.bukti alerting Grafana/`
- Workflow CI: GitHub Actions pada repository ini

## Catatan Keamanan

Jangan mengunggah `.env`, App Password, token, atau kredensial ke repository. Gunakan `.env.example` sebagai template konfigurasi tanpa secret.
