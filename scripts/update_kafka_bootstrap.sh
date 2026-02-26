#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <broker1:9092,broker2:9092,broker3:9092>"
  exit 1
fi

BOOTSTRAP="$1"

kubectl -n org-microstack create configmap kafka-config \
  --from-literal=bootstrapServers="$BOOTSTRAP" \
  -o yaml --dry-run=client | kubectl apply -f -

echo "Updated kafka-config bootstrapServers=$BOOTSTRAP"
