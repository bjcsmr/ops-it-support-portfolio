#!/usr/bin/env bash
set -euo pipefail

# 阿里云 Ubuntu 服务器一键部署脚本
# 用法：上传整个 aliyun-ops-lab 目录后执行：bash scripts/deploy_remote.sh

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PROJECT_DIR"

echo "[1/5] 安装基础软件..."
sudo apt update
sudo apt install -y docker.io docker-compose-plugin curl vim htop net-tools

echo "[2/5] 启动 Docker..."
sudo systemctl enable --now docker

echo "[3/5] 启动运维实验服务..."
sudo docker compose up -d

echo "[4/5] 检查容器状态..."
sudo docker compose ps

echo "[5/5] 检查端口监听..."
ss -tulnp | egrep '(:8080|:3000|:9090|:9100|:3306|:6379)' || true

echo "部署完成："
echo "Nginx:      http://服务器IP:8080"
echo "Grafana:    http://服务器IP:3000  默认 admin/admin"
echo "Prometheus: http://服务器IP:9090"
