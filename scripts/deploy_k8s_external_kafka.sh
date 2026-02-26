#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
K8S_DIR="$ROOT_DIR/k8s"

kubectl apply -f "$K8S_DIR/namespace.yaml"
kubectl apply -f "$K8S_DIR/kafka-external-config.yaml"
kubectl apply -f "$K8S_DIR/auth-db.yaml"
kubectl apply -f "$K8S_DIR/catalog-db.yaml"
kubectl apply -f "$K8S_DIR/orders-db.yaml"
kubectl apply -f "$K8S_DIR/notifications-db.yaml"
kubectl apply -f "$K8S_DIR/services.yaml"
kubectl apply -f "$K8S_DIR/auth-service.yaml"
kubectl apply -f "$K8S_DIR/catalog-service.yaml"
kubectl apply -f "$K8S_DIR/orders-service.yaml"
kubectl apply -f "$K8S_DIR/notifications-service.yaml"
kubectl apply -f "$K8S_DIR/gateway.yaml"
kubectl apply -f "$K8S_DIR/frontend.yaml"
kubectl apply -f "$K8S_DIR/scaling-ha.yaml"

echo "Applied Kubernetes manifests for external Kafka topology."
echo "Do not apply k8s/kafka.yaml in this topology."
