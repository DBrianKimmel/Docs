# DNS

[Back](Services.md)

Domain Name Services (DNS) is provided by Pi-Hole.

Primary pihole uses the vip internal-dns.
The VIP information is:

``` bash
vrrp_instance VI_1 {
  state MASTER
  interface eth0
  virtual_router_id 1
  priority 255
  advert_int 1
  unicast_src_ip 172.16.2.13
  unicast_peer {
    172.16.22.20
  }
  authentication {
    auth_type PASS
    auth_pass ********
  }
  virtual_ipaddress {
    172.16.20.1/24
  }
}
```
