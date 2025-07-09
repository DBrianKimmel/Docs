# Network

[Back](../index.md)

## TOC

- [Devices](./Devices/index.md)
- [Name Service](./NameService/index.md)
- [Racks](./Racks/index.md)

## History

This is to document the design and setup of the PinkPoppy Network.
This network has evolved tremendously since it was first established in 2010.

The first setup used ISP supplied modem and router (all in one).
I soon split the modem and router by installing our first router with a built in access point.

A little later I installed the first separate access point near the wet bar.
This was a linksys AP and had a separate SSID.
This AP was killed in action by a Lightning strike nearby RIP.

The next setup was adding Ubiquity UniFi devices.
While this worked for a while, I was unhappy with the requirement to be a cloud dependant setup.

The next and latest setup is to use Tp-Link Omada enabled equipment.
This has zero cloud dependencies.

THe first iteration of the control software is installed on my z-book laptop.
The next iteration will be in a container running on a virtual server and reachable.
 thru a secured method, from everywhere.

My goal is to have a small amount of secure public access into a home network.
In addition, I want to have secure VPN access.

The internet is supplied currently by Spectrum.
We seem to get about 200 +/- mbps (2022).

In the network we have the following vendors managed gear:

- [Omada](Omada/index.md) Present

- [OpenWrt](OpenWrt/index.md) Possibly future
- [UniFi](Unifi/index.md) Past

along with some older and un-managed gear.

## Protocols

We have a lot of different protocols in the network:

- Bluetooth [BT]()
- Internet Protocol [IP](#ip-protocol)
- [LoRa]()
- [RF]() various rf protocols
- [Zigbee]()
- [Z-Wave]()
- [Thread]()

### IP Protocol

Ethernet

WiFi

## Topics

- [Access Points](AccessPoints.md)
- [Cloudflare](Cloudflare.md)
- [DHCP](DHCP.md)
- [DNS Zones](DNS_Zones.md)
- [Firewalls](Firewalls.md)
- [Internet](Internet.md)
- [IPv6-Addressing](./IPv6Addressing.md)
- [MAC Addressess](MacAddresses.md)
- [Monitoring](Monitoring.md)
- [Networks](Networks.md)
- [Out of Band](Ipmi.md)
- [Ports](Ports.md)
- [SubNets](Subnets.md)
- [Switches](Switches.md)
- [TailScale](Tailscale.md)
- [Vips](Vips.md)
- [Vlans](Vlans.md)
- [WiFi](Wifi.md)
- [Wireguard](Wireguard.md)
- [Wiring](Wiring.md)
- [ZeroTier](ZeroTier.md)

## Network Layouts

We have a number of different networks and vlans within the home.

The first is the Internet.
It comes on from our ISP [Spectrum](https://spectrum.com) and is presented as gigabit Ethernet by the cable modem.
It goes to a TP-Link Omada gateway/router [ER-605 Gateway](https://tplink.com) and feeds the WAN port.

The gateway has 4 output ports, called LAN-1 thru LAN-4, that are defined below.

### LAN-1

This port carries the Main, Trusted Network traffic.

## IpV6

## External Network

### Domain Registration

### Name-server Delegation

### DNS Records

## Internal Network

### Ports

- [Ports](Ports.md)

### Firewall

## References

- [Docker Networks-1](https://accesto.com/blog/docker-networks-explained-part-1/)
- [Ethernet](https://www.practicalnetworking.net/stand-alone/ethernet-wiring/)
- [No ISP](https://serverfault.com/questions/1083909/ipv6-distribute-an-ula-prefix-without-an-router)
