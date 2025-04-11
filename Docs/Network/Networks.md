# Networks

[Back](index.md)

This is the Homelab Networks documentation.

## Overview

We have a single feed of broadband internet from [Spectrum](https://spectrum.com).
With the advent of satellite services, the possibility of having multiple providers has become significant.
Our network design should consider that this may happen.

The first device the connection hits is the [Modem](#modem).
This modem breaks out the voice telephone lines and the Internet.
In addition to the telephone jack, the modem has a gigabit ethernet port.
This connects to the next device in our network - the gateway.

The Gateway.
The gateway is a router and firewall combination from TP-Link provisioned via Omada software.
This gateway has five gigabit ethernet ports.
The first port is an input port called the Wan port.

* Wan - A dynamic IP address supplied by the ISP.
* Lan-1 - 172.16.0.0/16 all the various computers in the house, may have vlans.
* Lan-2 - A control network for the network infrastructure
* Lan-3 - A DMZ lan.
* Lan-4 - xxx

## Modem

The modem breaks out the voice telephone lines and the Internet. In addition to the telephone jack, the modem has a gigabit ethernet port.

The modem is in bridged mode.
This passes the ISP's current IP assigned to us to the [Gateway](#gateway).

## Gateway

The gateway could be either a firewall or a router.
The input to the gateway is the Wan port.

## Access Points (AP)

[Wifi](wifi.md)

Access points are the Wi-Fi hubs of the network.
At first I was naming each SSID differently trying to keep track of the individual access points.

The current recommendation is that all APs have the same ID.
Although there are differing opinions, the consensus is to name them the same.

To that end, I will be renaming and reassigning the security to them all.
I will actually use 3 different names and put them on 3 networks in order to separate traffic.

* PinkPoppyMain  172.16.0.x/19
* PinkPoppyGuest 192.168.64.x/19
* PinkPoppyIot   192.168.128./19

The current passwords are visible in the control application.

### ap-01

The original access point was a Asus Wi-Fi router.
This combined a router and a set of Wi-Fi radios.
Today it is only an access point for Wi-Fi.
It used to be called dual band but is now known as Wi-Fi-5.

### ap-02

This access point was added around 2016 and is a Linksys-600

### ap-03

This access point was added around 2020 and is a Ubiquity xxx and managed by the UniFi software controller.

### ap-04

This access point is Wi-Fi-6 and was added in 2022.
It is managed via the Omada software controller.

## Lans/Vlans

172.16.x

* 0 Network equipment
* 1 Servers
* 2 Pi Primary Interfaces (Usually Ethernet)
* 3 Pi Secondary Interfaces
* 4 Other Computers Primary
* 5 Other Computers Secondary
* 6 Sensors
* 7 ?
* 8 Cameras
* 9 TV Sets
* 10 AV
* 11 Firestick
* 12 Echo
* 13 Hubs
* 14 Cell Phones
* 15 Sonoff - Switched Outlets
* 16 Wled
* 17
* 18
* 19
* 20 Vips
* 21
* 22
* 23 VM
* 24
* 25
* 26
* 27
* 28
* 29
* 30 DHCP
* 31 DHCP

### Internal Services

10.10.8.0/24

* 10.10.8.10 DNS
* DHCP
* 10.10.8.12 NTP

10.11.xx.0/24   Vlans

## References
