# Packet Tracer 企业网络实验：VLAN、Trunk、单臂路由与 ACL

## 实验目标
通过 Cisco Packet Tracer 搭建企业网络拓扑，练习网络运维常见基础：VLAN、Access/Trunk、网关、ACL、连通性排查。

## 核心知识点
- VLAN：把不同业务部门逻辑隔离；
- Trunk：让多 VLAN 流量通过交换机之间的链路；
- 单臂路由：用路由器子接口实现跨 VLAN 通信；
- ACL：控制不同网段之间访问权限。

## 排查思路
如果 PC 不能访问服务器，我会按这个顺序检查：IP/掩码/网关 → VLAN 是否正确 → 接口是否 up → Trunk 是否允许 VLAN → 路由器子接口配置 → ACL 是否误拦截。
