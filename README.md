# Django API Monitoring & Reliability Dashboard

A monitoring system for Django APIs using Prometheus and Grafana.

## Tech Stack
- Django
- Prometheus
- Grafana
- Docker

## Features
- API health monitoring
- Request rate tracking
- Latency monitoring
- CPU & memory metrics
- Real-time Grafana dashboards

## Architecture

Django API → Prometheus → Grafana

## Endpoints

/health  
/slow  
/metrics

## Run Django

python manage.py runserver

## Run Prometheus

docker run -p 9090:9090 -v ./prometheus.yml:/etc/prometheus/prometheus.yml prom/prometheus

## Run Grafana

docker run -d -p 3000:3000 grafana/grafana