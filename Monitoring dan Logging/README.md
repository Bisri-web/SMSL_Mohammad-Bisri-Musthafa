# Monitoring dan Logging — `mbisri18`

Implementasi ini memenuhi kebutuhan serving, monitoring Prometheus, visualisasi Grafana, dan satu alert rule Grafana untuk target **Skilled**.

## Struktur Penting

```text
Monitoring dan Logging
├── 1.bukti_serving
├── 2.prometheus.yml
├── 3.prometheus_exporter.py
├── 4.bukti monitoring Prometheus
├── 5.bukti monitoring Grafana
├── 6.bukti alerting Grafana
├── 7.inference.py
├── docker-compose.yml
└── grafana
```

## Inference API

Instal dependency dan jalankan API:

```powershell
cd "Monitoring dan Logging"
python -m pip install -r requirements.txt
python 7.inference.py
```

Endpoint utama:

- `GET /health`
- `POST /predict`
- `GET /metrics`

## Prometheus dan Grafana

```powershell
cd "Monitoring dan Logging"
docker compose up -d
```

Akses:

- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3000` (buat password administrator lokal melalui variabel `GF_SECURITY_ADMIN_PASSWORD`; jangan commit `.env`)

Prometheus memantau lima metrik inference utama: request count, request latency, prediction count, in-progress requests, dan model loaded.

## Bukti Screenshot

- Serving: `1.bukti_serving/`
- Prometheus: `4.bukti monitoring Prometheus/`
- Grafana: `5.bukti monitoring Grafana/`
- Alert rule: `6.bukti alerting Grafana/`

## Alert Grafana

Alert rule yang digunakan adalah `telco-churn-serving-p95` dengan metrik p95 inference latency. Untuk target Skilled, sediakan satu alert aktif beserta screenshot rule dan state-nya.

## Keamanan

Konfigurasi SMTP hanya boleh disimpan pada `.env` lokal. File `.env` dan log tidak boleh dipush ke repository. Gunakan `.env.example` sebagai template tanpa nilai rahasia.
