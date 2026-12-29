# KubePilot — Kubernetes Application Monitoring & Autoscaling

[![KubePilot CI](https://github.com/AshishVittal/KubePilot/actions/workflows/ci.yml/badge.svg)](https://github.com/AshishVittal/KubePilot/actions/workflows/ci.yml)

## Overview

KubePilot is a containerized Python application deployed on Kubernetes, designed to demonstrate application deployment, health monitoring, resource management, horizontal pod autoscaling, and observability.

The project simulates a real-world cloud-native application environment where workloads can increase and Kubernetes automatically adjusts application replicas based on CPU utilization.

## Architecture

```mermaid
flowchart TD
    A[User Request] --> B[Flask Application]
    B --> C[Docker Container]
    C --> D[Kubernetes Deployment]
    D --> E[Service]
    E --> F[Application Pods]
    G[Horizontal Pod Autoscaler] --> D
    H[Metrics Server] --> G
    I[Prometheus] --> J[Grafana]
    F --> I
```

## Technology Stack

| Category | Technologies |
|---|---|
| Application | Python, Flask |
| Containerization | Docker |
| Orchestration | Kubernetes, Minikube |
| Autoscaling | Kubernetes HPA |
| Monitoring | Prometheus, Grafana |
| Metrics | Metrics Server |
| Package Management | Helm |
| CI | GitHub Actions |
| Version Control | Git, GitHub |

## Key Features

### 1. Containerized Application
- Flask application packaged using Docker.
- Gunicorn used as the production WSGI application server.
- Dedicated health and workload simulation endpoints.

### 2. Kubernetes Deployment
- Kubernetes Deployment maintaining two application replicas.
- ClusterIP Service for internal application access.
- NGINX Ingress for HTTP routing.
- ConfigMap and Kubernetes Secret references for configuration.
- Readiness and liveness probes.

### 3. Horizontal Pod Autoscaling
- CPU-based autoscaling using Kubernetes HPA.
- Minimum replicas: 2.
- Maximum replicas: 6.
- CPU utilization target: 50%.

### 4. Monitoring and Observability
- Prometheus for metrics collection.
- Grafana for visualization.
- CPU and memory monitoring.
- Pod readiness and replica count monitoring.

### 5. Continuous Integration
GitHub Actions automatically:
1. Checks out the repository.
2. Sets up Python 3.13.
3. Installs application dependencies.
4. Runs automated unit tests.
5. Builds the Docker image.

## Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application information |
| `/health` | Application health check |
| `/work` | CPU-intensive workload simulation |

## Project Structure

```text
KubePilot/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── k8s/
│   ├── configmap.yaml
│   ├── deployment.yaml
│   ├── hpa.yaml
│   ├── ingress.yaml
│   ├── monitoring-values.yaml
│   └── service.yaml
│
├── tests/
│   └── test_app.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── app.py
└── requirements.txt
```

## Local Development

### Prerequisites
- Docker Desktop
- Minikube
- kubectl
- Helm

### Run the application

Clone the repository:

```powershell
git clone https://github.com/AshishVittal/KubePilot.git
cd KubePilot
```

Install dependencies and run tests:

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

### Build the Docker image

```powershell
docker build -t kubepilot:2.0 .
```

### Deploy to Minikube

Start the cluster and load the local image:

```powershell
minikube start
minikube image load kubepilot:2.0
```

Apply the Kubernetes configuration:

```powershell
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/hpa.yaml
kubectl apply -f k8s/ingress.yaml
```

**Note:** The Deployment expects a Kubernetes Secret named `kubepilot-secret`. Create that Secret in your cluster separately before applying the Deployment. Do not commit actual secret values to GitHub.

### Verify deployment

```powershell
kubectl get pods
kubectl get deployments
kubectl get services
kubectl get hpa
```

## Monitoring

Prometheus and Grafana are deployed using the Prometheus Community Helm chart.

Grafana can be accessed locally through port forwarding:

```powershell
kubectl port-forward -n monitoring svc/kube-prometheus-stack-grafana 3000:80
```

Open `http://localhost:3000`.

## Project Status

- [x] Flask application development
- [x] Docker containerization
- [x] Kubernetes deployment
- [x] Service and Ingress configuration
- [x] ConfigMap and Secret integration
- [x] Readiness and liveness probes
- [x] Horizontal Pod Autoscaling
- [x] Prometheus and Grafana monitoring
- [x] Automated application tests
- [x] GitHub Actions CI pipeline

## Author

**Ashish Vittal MR**

GitHub: [AshishVittal](https://github.com/AshishVittal)