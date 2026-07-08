#!/usr/bin/env bash
printf "\n[CPU/内存]\n"; uptime; free -h
printf "\n[磁盘]\n"; df -h
printf "\n[端口监听]\n"; ss -tulnp | head -80
printf "\n[Docker容器]\n"; docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}" || true
