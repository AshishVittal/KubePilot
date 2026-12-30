# KubePilot – Kubernetes Monitoring & Autoscaling

KubePilot is a containerized Python application deployed on Kubernetes. The project demonstrates how to deploy, manage, monitor, and automatically scale application workloads using Kubernetes, Docker, Prometheus, and Grafana.

The goal is to simulate a real-world cloud-native application environment and demonstrate practical DevOps and Kubernetes concepts.

## Project Overview

KubePilot demonstrates:

- Containerization using Docker.
- Kubernetes application deployment and service exposure.
- ConfigMap and Secret-based configuration management.
- Liveness and readiness health probes.
- Horizontal Pod Autoscaling (HPA).
- CPU and memory monitoring using Prometheus.
- Grafana dashboards for workload visualization.
- Automated application testing and Docker image building using GitHub Actions.

## Architecture

```text
             Developer
                 |
                 v
             GitHub
                 |
                 v
          GitHub Actions
          (CI Pipeline)
                 |
          Build & Test
                 |
                 v
            Docker Image
                 |
                 v
          Kubernetes Cluster
              (Minikube)
                 |
          NGINX Ingress
                 |
                 v
            Kubernetes
              Service
                 |
          +------+------+
          |             |
          v             v
       Pod 1          Pod 2
          |             |
          +------+------+
                 |
          KubePilot Flask App

          Monitoring Layer
                 |
          +------+------+
          |             |
          v             v
       Prometheus     Grafana
          |
          v
   Kubernetes Metrics
   and Application Pods

       Horizontal Pod
       Autoscaler (HPA)
                 |
       Automatically adjusts
        replica count
```

## Technology Stack

| Category | Technologies |
|---|---|
| Application | Python, Flask |
| Application Server | Gunicorn |
| Containerization | Docker |
| Orchestration | Kubernetes |
| Local Cluster | Minikube |
| Package Management | Helm |
| Ingress | NGINX Ingress Controller |
| Autoscaling | Kubernetes HPA |
| Monitoring | Prometheus |
| Visualization | Grafana |
| CI | GitHub Actions |
| Version Control | Git, GitHub |
| Operating System | Windows 11 |

## Application Endpoints

The KubePilot application exposes three HTTP endpoints.

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Returns application information and running status |
| `/health` | GET | Returns application health status |
| `/work` | GET | Executes a simulated CPU-intensive workload |

### Workload Simulation

The `/work` endpoint performs repeated SHA-256 hashing operations to simulate CPU-intensive application activity.

This workload helps demonstrate Kubernetes resource monitoring and Horizontal Pod Autoscaling.

## Kubernetes Deployment

The application runs inside Docker containers and is deployed to a local Kubernetes cluster using Minikube.

### Kubernetes Resources

- **Deployment:** Manages application pods and replica count.
- **Service:** Exposes the application internally within the cluster.
- **Ingress:** Provides HTTP routing through the NGINX Ingress Controller.
- **ConfigMap:** Stores non-sensitive application configuration.
- **Secret:** Stores sensitive configuration values.
- **Horizontal Pod Autoscaler:** Automatically adjusts the number of application replicas based on CPU utilization.

### Health Checks

KubePilot uses Kubernetes readiness and liveness probes.

- **Readiness Probe:** Determines whether a pod is ready to receive traffic.
- **Liveness Probe:** Checks whether the application is healthy and should continue running.

Both probes use the `/health` endpoint.

## Horizontal Pod Autoscaling

KubePilot uses Kubernetes Horizontal Pod Autoscaler (HPA) to automatically adjust application replicas based on CPU utilization.

**Configuration:**

| Setting | Value |
|---|---|
| Minimum replicas | 2 |
| Maximum replicas | 6 |
| CPU utilization target | 50% |

### Autoscaling Test

The application was tested under simulated CPU-intensive workloads.

Observed behaviour:

1. Application starts with 2 replicas.
2. CPU utilization increases when workload requests are generated.
3. HPA detects increased CPU utilization.
4. Kubernetes scales the deployment up to 6 replicas.
5. After workload stops and CPU utilization decreases, HPA scales the deployment back down to 2 replicas.

This demonstrates automatic workload scaling based on resource utilization.

## Monitoring with Prometheus and Grafana

Prometheus collects Kubernetes metrics, while Grafana visualizes application and infrastructure performance through dashboards.

The monitoring setup includes:

- Pod CPU utilization.
- Pod memory consumption.
- Pod readiness and health.
- Deployment desired and available replica counts.

### Grafana Monitoring Dashboard

The following screenshots show the monitoring dashboards created for KubePilot.

**Complete Monitoring Dashboard**

![KubePilot Grafana Dashboard](screenshots/kubepilot-dashboard.png)

**CPU Usage**

![CPU Usage](screenshots/cpu-usage.png)

**Memory Usage**

![Memory Usage](screenshots/memory-usage.png)

**Pod Health**

![Pod Health](screenshots/pod-health.png)

**Replica Count**

![Replica Count](screenshots/replica-count.png)

## Continuous Integration – GitHub Actions

KubePilot uses GitHub Actions to automate application validation and Docker image building.

The CI pipeline is triggered when changes are pushed to the `main` branch or when a pull request targets `main`.

### CI Pipeline Steps

1. Checkout the GitHub repository.
2. Set up the Python 3.13 environment.
3. Install application dependencies.
4. Execute automated unit tests.
5. Build the Docker image.

The pipeline helps verify application functionality and ensures that the Docker image can be built successfully.

## Project Structure

```text
KubePilot/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── ingress.yaml
│   ├── hpa.yaml
│   └── monitoring-values.yaml
│
├── screenshots/
│   ├── cpu-usage.png
│   ├── kubepilot-dashboard.png
│   ├── memory-usage.png
│   ├── pod-health.png
│   └── replica-count.png
│
├── tests/
│
├── app.py
├── Dockerfile
├── requirements.txt
├── .dockerignore
├── .gitignore
└── README.md
```

## Running the Project Locally

### Prerequisites

Install the following tools:

- Python
- Docker Desktop
- Minikube
- kubectl
- Helm
- Git

### 1. Clone the repository

```powershell
git clone https://github.com/AshishVittal/KubePilot.git
cd KubePilot
```

### 2. Install Python dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run application tests

```powershell
python -m unittest discover -s tests -v
```

### 4. Build Docker image

```powershell
docker build -t kubepilot:2.0 .
```

### 5. Start Minikube

```powershell
minikube start
```

### 6. Load Docker image into Minikube

```powershell
minikube image load kubepilot:2.0
```

### 7. Deploy Kubernetes resources

```powershell
kubectl apply -f k8s/
```

Note: Create the Kubernetes Secret separately before deploying if it has not already been created. Do not commit sensitive Secret values to GitHub.

### 8. Verify deployment

```powershell
kubectl get deployments
kubectl get pods
kubectl get services
kubectl get hpa
```

### 9. Monitor resource utilization

```powershell
kubectl top nodes
kubectl top pods
```

## Key Learning Outcomes

Through this project, I gained practical experience with:

- Containerizing Python applications using Docker.
- Deploying and managing workloads in Kubernetes.
- Understanding Kubernetes Deployments, Services, and Ingress.
- Managing application configuration using ConfigMaps and Secrets.
- Implementing Kubernetes health probes.
- Configuring and testing Horizontal Pod Autoscaling.
- Monitoring CPU and memory utilization.
- Building Grafana monitoring dashboards.
- Automating testing and Docker image builds using GitHub Actions.
- Working with Kubernetes through kubectl and Helm.

## Repository

**GitHub:** https://github.com/AshishVittal/KubePilot

---

**Project:** KubePilot  
**Focus:** Kubernetes | Docker | DevOps | Monitoring | Autoscaling | CI