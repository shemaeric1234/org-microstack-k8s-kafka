#!/usr/bin/env bash
set -euo pipefail

# Usage:
# ./scripts/load_images_to_multipass_k3s.sh [k8s-cp k8s-w1 k8s-w2]
# If no node names are provided, defaults are used.

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NODES=("${@:-}")
if [[ ${#NODES[@]} -eq 1 && -z "${NODES[0]}" ]]; then
  NODES=(k8s-cp k8s-w1 k8s-w2)
fi

IMAGES=(
  "org-microstack/auth-service:latest|$ROOT_DIR/services/auth-service"
  "org-microstack/catalog-service:latest|$ROOT_DIR/services/catalog-service"
  "org-microstack/orders-service:latest|$ROOT_DIR/services/orders-service"
  "org-microstack/notifications-service:latest|$ROOT_DIR/services/notifications-service"
  "org-microstack/gateway:latest|$ROOT_DIR/gateway"
  "org-microstack/frontend:latest|$ROOT_DIR/frontend"
)

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

for item in "${IMAGES[@]}"; do
  image="${item%%|*}"
  context="${item##*|}"
  tar_name="${image//\//_}"
  tar_name="${tar_name//:/_}.tar"

  echo "Building $image from $context"
  docker build -t "$image" "$context"
  docker save -o "$TMP_DIR/$tar_name" "$image"

  for node in "${NODES[@]}"; do
    echo "Loading $image into $node"
    multipass transfer "$TMP_DIR/$tar_name" "$node:/home/ubuntu/$tar_name"
    multipass exec "$node" -- sudo k3s ctr images import "/home/ubuntu/$tar_name"
    multipass exec "$node" -- rm -f "/home/ubuntu/$tar_name"
  done
done

echo "All images imported into nodes: ${NODES[*]}"
