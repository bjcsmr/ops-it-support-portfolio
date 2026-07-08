# Cisco Packet Tracer 企业网络实操手册

## 实验目标
搭建一个小型企业网络：办公网、服务器区、访客网、管理网分 VLAN 隔离，通过路由器实现跨 VLAN 通信，并使用 ACL 限制访客访问服务器区。

## 拓扑规划
- R1：企业出口/三层网关
- SW1：核心交换机
- SW2：接入交换机
- PC1/PC2：办公网 VLAN10
- Server1：服务器区 VLAN20
- Guest-PC：访客网 VLAN30
- Admin-PC：管理网 VLAN99

## IP 规划
| 区域 | VLAN | 网段 | 网关 |
|---|---:|---|---|
| 办公网 | 10 | 192.168.10.0/24 | 192.168.10.1 |
| 服务器区 | 20 | 192.168.20.0/24 | 192.168.20.1 |
| 访客网 | 30 | 192.168.30.0/24 | 192.168.30.1 |
| 管理网 | 99 | 192.168.99.0/24 | 192.168.99.1 |

## 验收动作
1. PC1 ping Server1 成功；
2. Guest-PC ping Server1 失败；
3. Admin-PC 能 ping SW1 管理地址；
4. `show vlan brief` 能看到 VLAN10/20/30/99；
5. `show interfaces trunk` 能看到 trunk 链路；
6. `show access-lists` 能看到 ACL 命中。

## 面试表达
我用 Packet Tracer 做过小型企业网络实验，重点练习 VLAN 划分、Access/Trunk 端口、单臂路由、ACL 访问控制和故障排查。比如访客网不能访问服务器区，我会从 IP、网关、VLAN、端口模式、Trunk、ACL 顺序逐层排查。
