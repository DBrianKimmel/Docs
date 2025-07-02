# DHCP

[Back](index.md)

DHCP stands for Dynamic Host configuration protocol.
It provides a mechanism for automatically allocating IP (IPv4) addresses to network devices e.g. computers.

Every device in an IP network requires a valid IP configuration.
There are two ways to configure IP configuration to a device: manually and dynamically.
In the manual method, we manually assign IP configuration to devices.
In the dynamic method, we configure the DHCP service.
The DHCP service automatically provides IP configuration to devices.

DHCP uses a four-step process to enable clients to lease an IP address configuration:

    DHCP DISCOVER: Client broadcasts that it needs to lease an IP configuration from a DHCP server
    DHCP OFFER: Server broadcasts to offer an IP configuration
    DHCP REQUEST: Client broadcasts to formally ask for the offered IP configuration
    DHCP ACKNOWLEDGE (ACK): Server broadcasts confirming the leased IP configuration

These broadcasts use ports 67/udp and 68/udp.
If you're not familiar with how DHCP works, see
[Static and dynamic IP address configurations: DHCP deployment](https://www.redhat.com/sysadmin/static-dynamic-ip-2).

There are potentially a lot of DHCP sources within the Pink Poppy Network.

* Router-01 (Asus AC1700) Now only an AP
* Router-02 (Unifi) Decomissioned
* Router-11 (Omada) current
* PiHole-01 (deb01) current

It is paramount for us to only have ONE dhcp server.

## Options

DHCP option 2 informs the client about the time zone offset (in seconds).

DHCP option 42 specifies a list of NTP servers available to the client by IP address.

DHCP option 66 provides the IP address or the hostname of a single provisioning server where devices will be redirected to get their configuration files.

Option 12 is used to identify the client’s name against the DHCP server in order to make special configuration from the server side, this is similar to option 60 and 125.

## References

* [Article 1](https://stevessmarthomeguide.com/understanding-dhcp-home-networks/)
* [Tutorial](https://www.computernetworkingnotes.com/ccna-study-guide/what-dhcp-is-and-types-of-dhcp-explained.html)
