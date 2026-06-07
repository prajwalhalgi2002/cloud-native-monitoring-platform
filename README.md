# Cloud Native Monitoring Platform

## Overview

A cloud-native observability platform built using Python, Docker, Prometheus, Grafana, Loki, and Promtail.

## Features

- Flask Application
- Docker Compose Deployment
- Prometheus Metrics
- Grafana Dashboards
- Loki Log Aggregation
- Promtail Log Collection
- GitHub Actions CI

## Architecture

Client
↓
Flask App
↓
Prometheus Metrics
↓
Grafana Dashboard

Logs
↓
Promtail
↓
Loki
↓
Grafana Explore

## Run

docker compose up --build

## Access

Flask

http://localhost:5000

Prometheus

http://localhost:9090

Grafana

http://localhost:3000

Username: admin

Password: admin

Loki

http://localhost:3100