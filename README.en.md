# Day 6 - Prometheus + Grafana Monitoring

## What we did:
Launched Flask app, Prometheus and Grafana
together using Docker Compose.

## Files:
- app.py - Flask app (with metrics)
- Dockerfile - Image instructions
- docker-compose.yml - 3 containers
- prometheus.yml - Prometheus config
- requirements.txt - Python libraries

## Ports:
- 5000 - Flask app
- 9090 - Prometheus UI
- 3000 - Grafana UI

## Commands:
- docker compose up -d
- docker compose down
