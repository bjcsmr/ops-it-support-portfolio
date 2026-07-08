# 阿里云服务器运维与故障排查实验室

基于个人阿里云轻量应用服务器搭建 Linux 运维实验环境，用于练习云服务器、Docker、Nginx、MySQL、Redis、Prometheus/Grafana 监控和常见故障排查。

## 快速部署

```bash
sudo apt update
sudo apt install -y docker.io docker-compose-plugin git curl vim net-tools htop
cd aliyun-ops-lab
docker compose up -d
docker ps
```

访问：Nginx `http://服务器IP:8080`，Prometheus `http://服务器IP:9090`，Grafana `http://服务器IP:3000`。

## 面试可讲点

云服务器实例状态、公网IP/内网IP、安全组、防火墙、端口监听、容器日志、Nginx配置、数据库连接、监控指标和故障SOP。


## 面试讲解版本
这个项目是我用个人阿里云 Ubuntu 服务器做的运维实验环境，主要练习 Linux 服务器、Docker 容器、Nginx、MySQL、Redis、Prometheus、Grafana 等服务的部署和排障。比如服务访问不了时，我会先看安全组和端口监听，再看容器状态、服务日志、系统资源，最后整理故障记录。这个项目让我对云服务器、容器部署、端口映射、日志排查和监控告警有了比较直观的理解。

## 常见故障模拟
| 故障 | 排查命令 | 处理思路 |
|---|---|---|
| 页面打不开 | `curl -I http://127.0.0.1:8080` / `ss -tulnp` | 检查端口、容器、Nginx 日志、安全组 |
| 容器异常退出 | `docker ps -a` / `docker logs <name>` | 查看退出码和日志，重启或修配置 |
| 磁盘占满 | `df -h` / `du -sh *` | 清理日志、镜像、无用容器 |
| CPU 占用高 | `top` / `ps -ef` | 定位进程，判断是否异常 |
| MySQL 连不上 | `docker logs mysql` / `ss -tulnp | grep 3306` | 检查容器、端口映射、密码和网络 |
