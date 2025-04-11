# DNS Zones

[Back](index.md)

The overall DNS zone for this will be pinkpoppy.net.
This is a domain that I have purchased from domains.com

The zone has DNS provided by Cloudflare so I can control it.

## External

There are only a few DNS names visible to the outside world:

* WWW
* mail

These zones all point to the external IP address we get from Spectrum.
This address is updated by a docker process that sends the address to cloudflare (and anyone else we want) within 5 minutes of it changing.

### WWW

### Mail

## Internal

There are a whole lot of services available within the home.
The are all available from within the home as well as via a VPN connection when we are away from Pink Poppy.

There is a dashboard launcher for many of the services.
Currently it is implemented by a Heimdall container.

Since most of the services are provided by real servers, virtual servers and containers, the services have a fixed IP (v4) address.
The fixed IP may be a VIP or a real IP address.

All addresses are within the 172.16.0.0/16 network.
This network is known as lan.pinkpoppy.net.
Load balancers may provide the VIP addresses.
At this point (2021-12-21) no vlans are defined or implemented.

Internal DNS is available (while on the pp lan) at the address of 172.16.23.151:53.
