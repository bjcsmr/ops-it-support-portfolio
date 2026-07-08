# Cisco Packet Tracer 配置命令参考

## 交换机VLAN

```text
enable
configure terminal
vlan 10
 name OFFICE
vlan 20
 name SERVER
vlan 30
 name GUEST
vlan 99
 name MGMT
```

## Access口

```text
interface fa0/1
 switchport mode access
 switchport access vlan 10
```

## Trunk口

```text
interface fa0/24
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,99
```

## 单臂路由

```text
interface g0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
interface g0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
interface g0/0.30
 encapsulation dot1Q 30
 ip address 192.168.30.1 255.255.255.0
```

## ACL示例：禁止访客访问服务器区

```text
access-list 100 deny ip 192.168.30.0 0.0.0.255 192.168.20.0 0.0.0.255
access-list 100 permit ip any any
interface g0/0.30
 ip access-group 100 in
```
