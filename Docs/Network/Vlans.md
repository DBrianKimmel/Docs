# Vlans

[Back](index.md)

* [Net](Networks.md)
* [Access Points](AccessPoints.md)

Basically, a Vlan breaks up a network broadcast domain into smaller broadcast domains.
A broadcast in one vlan is isolated from the other vlans.
The VLAN is like a virtual switch in concept.

By default, switches forward broadcast messages.
To control and limit broadcast messages, switches use VLANs.
A VLAN defines a logical boundary for broadcast messages.
If a VLAN is defined, the switch forwards broadcast messages only inside the VLAN.

VLANs optimize networks by reducing the area of broadcast messages, but they cause problems for applications that rely on broadcast messages.
For example, DHCP uses broadcast messages to enable communication between DHCP clients and the DHCP server.

The primary function of a VLAN is to separate layer 2 traffic.
Hosts in one VLAN cannot communicate with hosts in another VLAN without extra services.
An example service is a router to pass packets between the VLANs.

So vlans are basically separate virtual lans.
Imagine your pfsense router is a 16 port router, and each vlan is 1 of those ports.
You create rules that block communication between ports (the vlans).

On the switch you set what ports belong to what vlans either tagged or untagged.
Tagged ports are where devices that are plugged into them know about vlans.
Untagged ports are where devices plugged into them do not know about vlans
 such as computers, or dumb switches.

How you use vlans to separate your network into different networks/lans is up to you!
Commonly people put IoT on a vlan, sometimes kids on another.
Whatever makes sense to you.

Typically, each vlan will have its own subnet, usually in the private ipv4 address space.
Each VLAN needs a DHCP server and IP pool.

To subdivide a network into VLANs, one configures network equipment.
Simpler equipment might partition only each physical port (if even that), in which case each VLAN runs over a dedicated network cable.
More sophisticated devices can mark frames through VLAN tagging, so that a single interconnect (trunk) may be used
to transport data for multiple VLANs.
Since VLANs share bandwidth, a VLAN trunk can use link aggregation, quality-of-service prioritization, or both to route data efficiently.

VLANs can also help create multiple layer 3 networks on a single physical infrastructure.
VLANs are data link layer (OSI layer 2) constructs, analogous to Internet Protocol (IP) subnets,
 which are network layer (OSI layer 3) constructs.
In an environment employing VLANs, a one-to-one relationship often exists between VLANs and IP subnets,
 although it is possible to have multiple subnets on one VLAN.

![Figure 1](images/vlans-1sw-3vlan.gif)

## The man-in-middle attack on DHCP server

In such an attack, an attacker configures a replicated DHCP server on his device and connects that device to the local network.
When a DHCP client sends a local broadcast message to obtain an IP configuration, the attacker's device receives this message and lease a modified IP configuration to the client.

The modified IP configuration contains all addresses the same except the gateway IP address.
This configuration contains the gateway IP address of the attacker's device instead of the original gateway.
When the client uses this modified configuration, all packets sent by the client to the default gateway reach the attacker device.
The attacker device reroutes them to the original gateway.

Since all packets sent by the client reach the default gateway through the attacker device, the attacker can make a copy of all packets or can steal the sensitive information from the packets.
This attack is known as the man-in-middle attack on the DHCP server.

Let's take a simple example to understand how it works.

The following image shows an example network.
In this network, the client receives an IP configuration from the DHCP server and uses the received IP configuration to connect to the remote network.

## Access Ports and End-Host Devices

Earlier we mentioned Access ports typically face end-host devices like workstations or printers or servers.

Part of the reason for this is that switches do not add a VLAN tag when sending traffic out an Access Port.

This allows a host to operate without any knowledge of the VLAN they are connected to.

In a way, the hosts are, intentionally, completely blind to the existence or use of VLANs.
Hosts simply send data on a network without any knowledge of VLANs, or the switches they might be connected to.

There was a point in the early days of Networking where certain end-devices would react negatively if they received a frame with a VLAN tag.
For such systems, which were strictly expecting only the typical fields in an Ethernet header,
 the frames which included a VLAN tag might appear as a malformed Ethernet header.

However, this was rare, as the construction of the VLAN tag was intentionally designed to avoid being
 interpreted as a malformed frame (this will make more sense in the next section).

Either way, the general precedent is traffic to end-hosts should not include any VLAN tags,
 Hosts can and should remain blissfully ignorant of what VLANs they are in, or even whether VLANs are being utilized at all.

A possible exception would be if a single Physical Host is hosting multiple Virtual Machines (VMs) — like a Hypervisor.
In some cases, each of those VMs need to exist in separate VLANs.
Therefore, the Physical Host must be connected to a Trunk port, and must send and received VLAN tags in order to confine
 the virtual machine traffic to a specific VLAN.

## VLAN terminology glossary

The following are some important terms and concepts to understand.
These will help you grasp diagrams and examples of VLAN setups and translate them to your own equipment:

### VLAN Id VID

This is the number, 1-4095 of the VLAN.
This is used by networking equipment to recognize and group members of the same VLAN together.
It is important to realize that the number is all that matters.
If you label VLAN 10 "Sally" on one switch and VLAN 10 "Jimmy" on another, the only thing the switches really care about is the VID

### Tag

A VLAN tag is a little piece of information added to a packet that tells networking equipment which VLAN that packet belongs to.

### Tagged

When setting up a VLAN-aware switch, you'll often come across the word tagged or untagged in the form of a checkbox or dropdown menu
 for each physical port on the switch or router (and sometimes the "CPU" is considered its own port,
 like in the case of OpenWrt or "bridge" in the case of Mikrotik - this is important for inter-VLAN routing
 which will be discussed later).
When selecting "tagged" - you are indicating to the switch that the traffic on that port with the VID you are marking as TAGGED
 should keep its VLAN tag when it leaves/enters the switch.

If a VLAN is tagged on a port and you connect a non-VLAN aware device, that traffic will be invisible to that device,
 while a VLAN-aware device will be able to pick up that traffic and filter it.
This is useful for trunking (also defined in this list).

Wireless Access Points (APs) can also have Vlans.
Think of a SSID on an AP as a switch port.
You can connect an end device to the network through either WiFi or Ethernet.
Each way of connecting can have a Vlan associated with the connection.

### Untagged (access port on Cisco)

The inverse of the above, you are telling the switch that traffic with the untagged VID will have its tag removed
 as it leaves the switch, so it will present to the connected device as if it is regular non-VLAN traffic.

### PVID

This is the physical port VID.
You can think of this as the "default" VLAN ID for the port, meaning that packets coming into/leaving the switch
 with no tag will be considered to be part of this VLAN.
You might be confused by the point of this when you also have untagged/access ports.
On Mikrotik if you select a PVID for a port it will automatically show that VID as untagged on that port,
 without you needing to manually add it.
On my TP-Link T1600G I had to choose a PVID for a port and select a port as untagged.
From what I can tell reading on forums, some vendors separate egress/ingress via untagged/PVID respectively.
Just know to make sure with your documentation which pattern your equipment follows.

### Trunk

This is one of my favorite and what I think is the most powerful parts of VLANs, trunks.
A trunk is formed when you tag multiple VIDs on a single port on one switch.
This port can then be used to connect another VLAN-aware switch and be able to use the same VLANs on that switch too.
A very real usage of this: I have 2 VLAN-aware switches in my network: a Mikrotik CRS-328 which is connected via a
 trunk port to a Mikrotik CRS-317.
This allows me to use extend my network and have the extra 10G SFP+ ports on the second switch,
 while still keeping the same network segmentation.

## Design

The pinkpoppy network is broken down into the following vlans.

* 1     Admin               10.87.0.0/20        Default vlan - not used
* 16    Management          10.87.16.0/24       Network Management
* 20    Secure (Trusted)    10.87.20.0/22       Secure Internal servers, workstations, laptops
* 24    Trusted             10.87.24.0/24       Servers
* 30    Guest               10.87.30.0/24       All guest things
* 40    IoT                 10.87.40.0/24       Internet Access (Echos, firesticks, smart tvs, Cell Phones)
* 41    IoT-N               10.87.41.0/24       No Internet access (appliances, Tasmota lighting switches & plugs, etc.)
* 50    Cameras             10.87.50.0/24       Cameras, Surveillance
* 60    Public               10.87.60.0/24       Public External services
* 70    Services            10.87.70.0/24       Services real and virtual
* 80    DMZ                 10.87.80.0/24       Open access
* 90    Printers            10.87.90.0/24       Can allow guest access
* 99    WAN                 10.87.99.0/24       ISP Modem transit only
* 128   AllInOne            10.87.128.0/20

* 110   Intrusion NetSec
* 120   Attacker
* 130   VPN Clients
* 140   Malware Analysis
* xxx   xxx                 10.87.250.0/24      future expansion.

### Base router config

This will set up the router and the default vlan (1).

* [Crosstalk Solutions Video 1](https://www.youtube.com/watch?v=UBtPme0RQ2U)
* [Mactelecom Video 2](https://www.youtube.com/watch?v=7i17jvrIjD0)
* [SPX Labs Video 3](https://www.youtube.com/watch?v=tGBSgAj82C8)
* [Omada Overview](https://www.youtube.com/watch?v=44gYQcHlCFk)

* Browse to the controller IP.
* Go to Settings => Wired Network => Lan and edit vlan #1.
* Set up the desired IP of the router.
* Wait 2+ Minutes
* Go to Clients
* Edit the Controller and set a fixed IP address.
* Browse to the New IP address when it is available

* [FAQ](https://www.tp-link.com/us/support/faq/)
* [assign Static IP addresses for Omada Devices](https://www.tp-link.com/us/support/faq/3199/)

### Default Vlan **1**

This vlan should end up being unused.
Originally, everything was in this vlan.

### Wan Vlan **9**

This vlan is used to haul the modem traffic from wherever the ISP modems are located to the router or firewall.
The Modem is currently located in the office closet.
The Router is currently located in the garage.
The switch in the office is connected to the garage by a 1Gb Fibre optic cable.

### Management Vlan **10**

Main/Management VLAN - all network equipment, router/firewall, switches, Wireless APs, etc are on this VLAN.

### Secure Vlan **20**

It requires a Omada Router (ER-605) 2+ POE switches (SG-2008-P) to power the access points and 2+ Access Points (EAP-620-HD).
Each switch needs to be connected to the router.

### Guest Vlan **30**

The guest network provides access to the internet only from the pink poppy house.
It blocks all private ip addresses.

### IoT Vlan **40**

This vlan ?

### IoT No Internet Vlan **41**

This vlan ?

### Cameras Vlan **50**

Cameras are connected to the server that is acting as a NVCR.
They can also be connected to the home-assistant server to allow camera feeds on the dashboards.
Cameras are rarely updated so they do not need internet access.

### Public Vlan **60**

This vlan ?

### Services Vlan **70**

These are private services offered only to secure members of the PinkPoppy domain.
They may be accesses by local devices that are on the xxx vlans.

### DMZ Vlan **80**

In computer security, a DMZ or demilitarized zone (sometimes referred to as a perimeter network or screened subnet)
 is a physical or logical subnetwork that contains and exposes an organization's external-facing services to an untrusted,
 usually larger, network such as the Internet.
The purpose of a DMZ is to add an additional layer of security to an organization's local area network (LAN):
 an external network node can access only what is exposed in the DMZ, while the rest of the organization's network
 is protected behind a firewall.
The DMZ functions as a small, isolated network positioned between the Internet and the private network.

Any service that is being provided to users on the external network can be placed in the DMZ.
The most common of these services are:

* Web servers
* Mail servers
* FTP servers
* VoIP servers

### Printers/Scanners Vlan **90**

Printing devices and scanning devices are both on this vlan.
It is blocked from internet access.
Both Wired and Wireless networks are for Printers/Scanners.

### AllInOne Vlan 128

All devices in one vlan

## Wired Networks

* Go to "Wired Networks" then "LAN' in left panel.
* Click on "Add Lan" in main panel.
* Add the lan name and id, click on dhcp range.
* Save.

## Wireless Networks

* Go to "Wireless" in left panel

## Profiles

* Go to "Wired Networks" then "LAN" in the left panel.
* Click on "Profile" on the top tab.
* Click on "Add Profile" in the main panel.
* Add "AllVLANS".
* Select "Networks/VLANs" in main panel.
* select all the vlans you have just created.
* Save.

## Traffic Isolation

Traffic needs to be specifically denied using ???

## Omada setup

* [Design](#design) the network
* Adopt all hardware
* Setup the controller (software in my case)
* Change all Omada devices addresses to static IPs.
* Create [Wired](#wired-networks) vlans
* Create [Wireless](#wireless-networks) networks
* Profiles

## Reference

* [Setup](https://community.tp-link.com/en/business/forum/topic/175956) Method 2
* [Article 1](https://pubudeux.com/vlans-for-the-homelab-a-beginners-guide-to-segmenting-networks/)
* [Article 2](https://stevessmarthomeguide.com/vlans-home-networks/)
* [Omada Setup Video](https://www.youtube.com/watch?v=ie38-OXuE94)
* [Vlan Video](https://www.youtube.com/watch?v=PY0YjW8jnEo)
* [Crosstalk Video](https://www.youtube.com/watch?v=UBtPme0RQ2U)
* [SPX Labs](https://www.youtube.com/watch?v=tGBSgAj82C8) Complete setup
* [MacTelecom Omada Setup](https://www.youtube.com/watch?v=7i17jvrIjD0) Complete setup
* [6 Part Tutorial](https://www.techtarget.com/searchnetworking/answer/VLAN-vs-subnet-Whats-the-difference)
