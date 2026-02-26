# Org Microstack

A minimal microservices stack with:
- 4 Django services (`auth`, `catalog`, `orders`, `notifications`)
- React + Material UI frontend
- NGINX API gateway with JWT auth check
- Docker Compose for local all-in-one runs
- Kubernetes manifests for cluster deployment

## Architectures

### 1) Local all-in-one
Uses `docker-compose.yml` and runs Kafka in Docker.

### 2) Multipass production-style
Runs app services on Kubernetes and Kafka on dedicated VM brokers (external to Kubernetes).
Use this for scalability and fault tolerance.

Guide: `infra/multipass/README.md`

## Kubernetes (External Kafka)
Use these manifests/scripts for external Kafka:
- `k8s/kafka-external-config.yaml`
- `k8s/scaling-ha.yaml`
- `scripts/deploy_k8s_external_kafka.sh`
- `scripts/update_kafka_bootstrap.sh`

Apply:

```bash
./scripts/load_images_to_multipass_k3s.sh
./scripts/deploy_k8s_external_kafka.sh
./scripts/update_kafka_bootstrap.sh "<broker1:9092,broker2:9092,broker3:9092>"
```

Do not apply `k8s/kafka.yaml` when Kafka is hosted on separate VMs.

## Included HA Controls
- `replicas: 2` for gateway, frontend, and backend services
- Readiness/liveness probes
- CPU/memory requests + limits
- Pod anti-affinity
- PodDisruptionBudget
- HorizontalPodAutoscaler (requires metrics-server)
