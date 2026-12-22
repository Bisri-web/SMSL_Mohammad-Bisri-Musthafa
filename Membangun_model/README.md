# Membangun Model — mbisri18

Dataset: Telco Customer Churn. Jalankan dari folder ini setelah instalasi `pip install -r requirements.txt`:

```powershell
python ..\Eksperimen_SML_mbisri18\preprocessing\automate_mbisri18.py
Copy-Item ..\Eksperimen_SML_mbisri18\preprocessing\telco_churn_preprocessed.csv .\data_preprocessing\
mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5000
```

Di terminal lain:

```powershell
python modelling.py --data data_preprocessing/telco_churn_preprocessed.csv
python modelling_tuning.py --data data_preprocessing/telco_churn_preprocessed.csv
```

Baseline menggunakan `mlflow.sklearn.autolog()`. File tuning memakai RandomizedSearchCV dan manual logging lima metrik utama Scikit-learn (accuracy, precision, recall, F1, ROC-AUC), parameter, model, classification report JSON, confusion matrix, dan salinan model.

Simpan screenshot **asli** MLflow Tracking UI pada `screenshoot_dashboard.jpg` (tabel eksperimen/run) dan `screenshoot_artifak.jpg` (run > Artifacts). Jangan gunakan gambar placeholder sebagai bukti.
