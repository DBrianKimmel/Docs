# VIP (Virtual IP Addresses)

[Back](index.md)

## x

* [Homelab](../../Docs/Homelab.md)
* [Ports](../../Docker/Docs/Ports.md)

In order to provide Highly Available (HA) services for pink poppy, several vips will be defined.

* Web Services from the internet.
* Internal DNS for all services.

These HA services will use IP addresses provided by keepalived running on a Raspberry PI and a Virtual Server running under ProxMox.
See Keepalived container under Docker.

## Internal DNS

172.16.20.2

## Web Pages

172.16.20.3

## Vips

172.16.20.2     dns
172.16.20.3     www
172.16.20.4     mqtt
172.16.20.5     heimdall
172.16.20.6     ?
172.16.20.254   gateway
