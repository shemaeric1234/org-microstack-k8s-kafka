# Multipass Deployment: Kubernetes + External Kafka VMs

This topology runs:
- Kubernetes app stack on Multipass VMs
- Kafka on dedicated Multipass VMs (outside Kubernetes)
- Kafka UI on a separate VM

## Target Topology
- `k8s-cp` (control plane)
- `k8s-w1`, `k8s-w2` (workers)
- `kafka-1`, `kafka-2`, `kafka-3` (Kafka KRaft quorum)
- `kafka-ui` (optional)

## 1. Create Multipass VMs

```bash
multipass launch --name k8s-cp --cpus 2 --memory 4G --disk 30G 22.04
multipass launch --name k8s-w1 --cpus 2 --memory 4G --disk 30G 22.04
multipass launch --name k8s-w2 --cpus 2 --memory 4G --disk 30G 22.04

multipass launch --name kafka-1 --cpus 2 --memory 4G --disk 30G 22.04
multipass launch --name kafka-2 --cpus 2 --memory 4G --disk 30G 22.04
multipass launch --name kafka-3 --cpus 2 --memory 4G --disk 30G 22.04
multipass launch --name kafka-ui --cpus 1 --memory 2G --disk 20G 22.04
```

Get IPs:

```bash
multipass list
```

## 2. Build Kubernetes Cluster (k3s)

Install k3s server on control plane:

```bash
multipass exec k8s-cp -- bash -lc 'curl -sfL https://get.k3s.io | sh -'
```

Get join token:

```bash
TOKEN=$(multipass exec k8s-cp -- sudo cat /var/lib/rancher/k3s/server/node-token)
CP_IP=$(multipass info k8s-cp | awk '/IPv4/{print $2; exit}')
```

Join workers:

```bash
multipass exec k8s-w1 -- bash -lc "curl -sfL https://get.k3s.io | K3S_URL=https://$CP_IP:6443 K3S_TOKEN=$TOKEN sh -"
multipass exec k8s-w2 -- bash -lc "curl -sfL https://get.k3s.io | K3S_URL=https://$CP_IP:6443 K3S_TOKEN=$TOKEN sh -"
```

Pull kubeconfig locally:

```bash
mkdir -p ~/.kube
multipass exec k8s-cp -- sudo cat /etc/rancher/k3s/k3s.yaml > ~/.kube/org-microstack-k3s.yaml
sed -i '' "s/127.0.0.1/$CP_IP/" ~/.kube/org-microstack-k3s.yaml
export KUBECONFIG=~/.kube/org-microstack-k3s.yaml
kubectl get nodes
```

Install metrics-server (required by HPA):

```bash
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
```

## 3. Deploy Kafka Cluster on Dedicated VMs

Copy Kafka compose file to each Kafka VM:

```bash
for n in 1 2 3; do
  multipass transfer infra/multipass/kafka-broker-compose.yaml kafka-$n:/home/ubuntu/kafka-broker-compose.yaml
done
```

Install Docker on each Kafka VM:

```bash
for n in 1 2 3; do
  multipass exec kafka-$n -- bash -lc 'sudo apt-get update && sudo apt-get install -y docker.io docker-compose-plugin && sudo usermod -aG docker ubuntu'
done
```

Create Kafka cluster ID once (run locally):

```bash
CLUSTER_ID=$(openssl rand -hex 16)
echo "$CLUSTER_ID"
```

Get Kafka IPs (run locally):

```bash
K1=$(multipass info kafka-1 | awk '/IPv4/{print $2; exit}')
K2=$(multipass info kafka-2 | awk '/IPv4/{print $2; exit}')
K3=$(multipass info kafka-3 | awk '/IPv4/{print $2; exit}')
QUORUM="1@$K1:9093,2@$K2:9093,3@$K3:9093"
```

Write `.env` and start broker on each VM:

```bash
multipass exec kafka-1 -- bash -lc "cat > /home/ubuntu/.env <<EOT
NODE_ID=1
KAFKA_HOST_IP=$K1
CLUSTER_ID=$CLUSTER_ID
CONTROLLER_QUORUM=$QUORUM
EOT
cd /home/ubuntu && sudo docker compose -f kafka-broker-compose.yaml --env-file .env up -d"

multipass exec kafka-2 -- bash -lc "cat > /home/ubuntu/.env <<EOT
NODE_ID=2
KAFKA_HOST_IP=$K2
CLUSTER_ID=$CLUSTER_ID
CONTROLLER_QUORUM=$QUORUM
EOT
cd /home/ubuntu && sudo docker compose -f kafka-broker-compose.yaml --env-file .env up -d"

multipass exec kafka-3 -- bash -lc "cat > /home/ubuntu/.env <<EOT
NODE_ID=3
KAFKA_HOST_IP=$K3
CLUSTER_ID=$CLUSTER_ID
CONTROLLER_QUORUM=$QUORUM
EOT
cd /home/ubuntu && sudo docker compose -f kafka-broker-compose.yaml --env-file .env up -d"
```

## 4. Deploy Kafka UI VM (Optional)

```bash
multipass transfer infra/multipass/kafka-ui-compose.yaml kafka-ui:/home/ubuntu/kafka-ui-compose.yaml
multipass exec kafka-ui -- bash -lc 'sudo apt-get update && sudo apt-get install -y docker.io docker-compose-plugin && sudo usermod -aG docker ubuntu'
```

```bash
BOOTSTRAP="$K1:9092,$K2:9092,$K3:9092"
multipass exec kafka-ui -- bash -lc "cat > /home/ubuntu/.env <<EOT
BOOTSTRAP_SERVERS=$BOOTSTRAP
EOT
cd /home/ubuntu && sudo docker compose -f kafka-ui-compose.yaml --env-file .env up -d"
```

Kafka UI URL:

```bash
KUI=$(multipass info kafka-ui | awk '/IPv4/{print $2; exit}')
echo "http://$KUI:8080"
```

## 5. Deploy Kubernetes App Stack with External Kafka

From project root:

```bash
./scripts/load_images_to_multipass_k3s.sh
./scripts/deploy_k8s_external_kafka.sh
./scripts/update_kafka_bootstrap.sh "$K1:9092,$K2:9092,$K3:9092"
kubectl -n org-microstack rollout restart deployment/auth-service deployment/catalog-service deployment/orders-service deployment/notifications-service
```

## 6. Verify HA and Fault Tolerance

```bash
kubectl -n org-microstack get pods -o wide
kubectl -n org-microstack get hpa
kubectl -n org-microstack get pdb
```

Kafka broker failure test:

```bash
multipass stop kafka-1
```

Expected: app remains up because clients still have `kafka-2` and `kafka-3` in bootstrap list.

## Notes
- Do **not** apply `k8s/kafka.yaml` in this topology.
- Current app code is minimal and does not yet produce/consume events, but connectivity is ready through `KAFKA_BROKERS`.
- For stronger durability, set Kafka data disk sizes larger and use external volumes.
