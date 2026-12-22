# Eksperimen SML — mbisri18

Dataset mentah berada di `data_raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`. Notebook `preprocessing/Eksperimen_mbisri18.ipynb` mencakup data loading, EDA, preprocessing manual, dan penyimpanan dataset siap latih. Jalankan notebook dari direktori `preprocessing` (atau sesuaikan ROOT jika memakai direktori kerja lain).

Otomatisasi yang mereplikasi langkah preprocessing notebook:

```powershell
python preprocessing/automate_mbisri18.py
```

Output `preprocessing/telco_churn_preprocessed.csv` berisi 7.043 baris dan fitur numerik hasil one-hot encoding dengan target `Churn` bernilai 0/1.
