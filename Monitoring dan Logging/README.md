# Monitoring & Logging — mbisri18

Dashboard is provisioned as **mbisri18 - Telco Churn Serving**. Five distinct Prometheus metrics are available: request count, request latency histogram, prediction count by class, in-progress request gauge, and model-loaded gauge. Grafana provisions a p95 latency alert rule.

## Run locally (PowerShell)

1. Train and export the tuned model from `Membangun_model`:
   `python modelling_tuning.py --data data_preprocessing/telco_churn_preprocessed.csv`
2. Start the API from this folder: `pip install -r requirements.txt; python 7.inference.py`
3. In a separate terminal, start Prometheus/Grafana: `docker compose up -d`
4. Open Prometheus at `http://localhost:9090` and Grafana at `http://localhost:3000` (user `mbisri18`, initial password `change-me-before-use`). Change the password before exposing the service.
5. Generate request traffic, then inspect `/metrics`, Prometheus Targets, and the Grafana dashboard. Grafana alerting rule provisioning is at `grafana/provisioning/alerting/alerts.yml`.
6. To enable email delivery, copy `.env.example` to `.env`, put your own SMTP user and app password in `.env`, and keep `.env` private (it is gitignored). For Gmail use an App Password, not your normal account password. Recreate Grafana with `docker compose up -d --force-recreate grafana`, check `docker compose logs grafana`, then use **Alerting → Contact points → More → Test**. The contact point used by the policy must be the one you test. Verify delivery in the recipient inbox.

Example request (replace values as desired):

```powershell
$body = @{ instances = @(@{ gender='Female'; SeniorCitizen=0; Partner='Yes'; Dependents='No'; tenure=1; PhoneService='No'; MultipleLines='No phone service'; InternetService='DSL'; OnlineSecurity='No'; OnlineBackup='Yes'; DeviceProtection='No'; TechSupport='No'; StreamingTV='No'; StreamingMovies='No'; Contract='Month-to-month'; PaperlessBilling='Yes'; PaymentMethod='Electronic check'; MonthlyCharges=29.85; TotalCharges='29.85' }) } | ConvertTo-Json -Depth 5
Invoke-RestMethod -Method Post -Uri http://localhost:8000/predict -ContentType 'application/json' -Body $body
```

Evidence folders are intentionally not populated with fabricated screenshots. After running the stack, capture actual serving output, Prometheus metrics, Grafana dashboard panels, alert rule, and notification delivery into the correspondingly named folders. Dashboard should show the Dicoding username `mbisri18`.
