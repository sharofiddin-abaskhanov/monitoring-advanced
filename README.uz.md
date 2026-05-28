# 6-Kun - Prometheus + Grafana Monitoring

## Nima qildik:
Flask app, Prometheus va Grafana ni
Docker Compose bilan birga ishga tushirdik.

## Fayllar:
- app.py - Flask app (metrics bilan)
- Dockerfile - Image ko'rsatmasi
- docker-compose.yml - 3 ta konteyner
- prometheus.yml - Prometheus config
- requirements.txt - Kutubxonalar

## Portlar:
- 5000 - Flask app
- 9090 - Prometheus UI
- 3000 - Grafana UI

## Buyruqlar:
- docker compose up -d
- docker compose down
