# DNS

[Back](../../Docs/index.md)

The goal of this service is it provide a safe, ad-blocked dns server to be used by all my computers.
The service should be caching so it won't impact daily operations unduly.
The service should also provide local dns service for all internal services and computers.
There should be no leaks of internal names to the outside world.

We are going to use Pi-Hole along with unbound to do all the work.
Since this is a critical function, we will make this a highly available service.

The primary service will be on a virtual server running under proxmox.
It will be serviced by a virtual IP (VIP) provided by keepalived.
IP: 172.16.22.20
Host: ubuntu-serv-01

The secondary service will be on a container within cluster-01

## Vip

Keepalived is running on two servers.
One is a raspberry pi (pi-13-pp) and the other is a virtual server (ubuntu-serv-02).
The VIP used will be 72.16.20.1.

These servers will have aliases, namely vip-serv-01 and vip-serv-02.
The vip will have an address of 172.16.20.1 and an alias of internal-dns.

## Vip service addressing

* 172.16.20.11  DNS via Pi-Hole
* 172.16.20.12  Mqtt Broker
* 172.16.20.13  tba
