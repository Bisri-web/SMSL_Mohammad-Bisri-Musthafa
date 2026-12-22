# SMSML — mbisri18

Submission target Skilled (3 poin) untuk klasifikasi Telco Customer Churn.

## Struktur utama

- `Eksperimen_SML_mbisri18/`: notebook eksperimen, raw data, preprocessing otomatis, dan data siap latih.
- `Membangun_model/`: baseline MLflow, tuning model, artefak, requirements, dan screenshot MLflow.
- `Workflow-CI/`: MLflow Project, data preprocessed, dan workflow retraining.
- `.github/workflows/retrain.yml`: workflow CI pada repository gabungan.
- `Monitoring dan Logging/`: inference API, Prometheus, Grafana dashboard, serta bukti alerting.
- `Eksperimen_SML_mbisri18.txt`, `Workflow-CI.txt`, dan `SMSML_mbisri18.txt`: penanda/link lokasi komponen submission.

## Status implementasi

- Preprocessing menghasilkan 7.043 baris dan 46 kolom numerik.
- Baseline MLflow berhasil dijalankan secara lokal.
- Tuning MLflow manual logging berhasil mencatat lima metrik, parameter, model, dan artefak evaluasi.
- MLflow Project dan inference API berhasil divalidasi.
- Bukti Prometheus, Grafana dashboard, dan alert rule tersedia pada folder masing-masing.

## Keamanan

Tidak ada `.env`, App Password, token, atau kredensial lain yang boleh disertakan dalam submission publik.
