# Omada

[Back](index.md)

[Download Site](https://www.tp-link.com/us/support/download/omada-software-controller/)

This is to document the design and setup of the PinkPoppy Network.
This network has evolved tremendously since it was first established in 2010.

The first setup used ISP supplied modem and router (all in one).
I soon split the modem and router by installing our first router with a built in access point.

A little later I installed the first separate access point near the wet bar.
This was a Linksys AP and had a separate SSID.
It finally gave up the ghost after a lightning storm passed by here.

The next setup was adding Ubiquity UniFi devices.
While this worked for a while, I was unhappy with the requirement to be a cloud dependant setup.

The next and latest setup is to use Tp-Link Omada enabled equipment.
This has zero cloud dependencies.
THe first iteration of the control software is installed on my z-book laptop.
The next iteration wil be in a container running on a virtual server.

## Topics

* [Overall Setup Video](https://www.youtube.com/watch?v=-mkU3rI9coE)
* [Crosstalk setup video](https://www.youtube.com/watch?v=UBtPme0RQ2U)
* [Firewall]()
* [Omada]() Network

## Addresses

## Controller

This provides access to and control of the TP-Link (Omada) network equipment.

* Label:                Controller-02
* Model:                OC-200 2.0
* MAC:                  54:AF:97:0B:FD:F1

* Port-01:              Switch-17 Port-03
* Port-02:

## Gateway

This router is located in the garage rack (Rack-03).
It is a small 5 port device that looks like a small switch.
Its WAN port is connected to the Spectrum modem in the office closet.
Its LAN port is connected to the main internal lan network.

* Label:                Router-03
* Model:                TL-ER-605 v 1.0
* MAC:                  10:27:F5:E7:79:67
* Port-1:     WAN       pp-? Port-?  (oc1-g2-1)
* Port-2
* Port-3
* Port-4
* Port-5:     LAN       Switch-17  Port-2

* Label:                Router-04
* Model:                ER-707-M2
* MAC:                  A8:29:48:24:B7:5B
* Port-1:
* Port-2:
* Port-3:               Sw-16  Port-18
* Port-4:
* Port-5:
* Port-6:
* Port-7:

## Access Points

See [Access Points](AccessPoints.md) for details.

## Switches

## Spare

Label:                      Switch-11
Serial Number:              Y216007000157
Model:                      TL-SG2210P v3.20
MAC Address:                60-A4-B7-CF-E3-28
IP Address:                 172.16.252.51
Firmware Version:           3.20.5 Build 20220909 Rel.75392
Remaining PoE Power:        99.84% / 60.90W

### Irrigation Panel (under g1)

This is the plywood panel to the right as you enter the garage thru the wide door.

* Label:                    Switch-12
* Model:                    TL-SG-2008-P v1.0
* MAC Address:              B0-A7-B9-A6-22-AA
* IP Address:               10.87.
* Firmware Version:         1.0.4 Build 20220707 Rel.55528
* Serial Number:            Y218082000531
* Remaining PoE Power:      86.29% / 53.50W

### Coat Closet (Near Foyer)

* Label:                    Switch-13
* Model:                    TL-SG-2008-P v1.0
* MAC Address:              60-A4-B7-CF-E6-85
* IP Address:               172.16.252.53
* Firmware Version:         1.0.4 Build 20220707 Rel.55528

### Office Desk-side

* Label:                    Switch-14
* Model:                    TL-SG-2008-P
* MAC Address:              34-60-F9-EE-3A-69
* IP Address:               172.16.252.54
* Firmware Version:         3.0.2 Build 20220909 Rel.75248
* Remaining PoE Power:      100.00% / 62.00W

### 8 Port (No poe)

* Label:                    Switch-15
* Model:                    TL-SG-2008
* MAC Address:              34-60-F9-C0-EA-B7
* IP Address:               172.16.252.55

### Rack-03 - 24 port

* Label:                    Switch-17
* Model:                    TL-SG-2428-P
* MAC Address:              14-EB-B6-CE-DD-CF
* IP Address:               172.16.252.57
* Remaining PoE Power:      96.60% / 241.50W
