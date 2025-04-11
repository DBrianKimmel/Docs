# IPv6 Addresses

[Back](./index.md)

[IPv4](./1-TempIpAddrs.md)

The Local IPv6 addresses are created using a pseudo-randomly allocated global ID.
They have the following format:

      | 7 bits |1|  40 bits   |  16 bits  |          64 bits           |
      +--------+-+------------+-----------+----------------------------+
      | Prefix |L| Global ID  | Subnet ID |        Interface ID        |
      +--------+-+------------+-----------+----------------------------+

Where:

      Prefix            FC00::/7 prefix to identify Local IPv6 unicast addresses.

      L                 Set to 1 if the prefix is locally assigned.
                        Set to 0 may be defined in the future.  See
                        Section 3.2 for additional information.

      Global ID         40-bit global identifier used to create a globally unique prefix.

      Subnet ID         16-bit Subnet ID is an identifier of a subnet within the site.

      Interface ID      64-bit Interface ID as defined in [ADDARCH].

## FDDB:9444:75B1:ssss::

## FDDB:9444:75B1::20:x:y     Vlan 20 - Secure

### FDDB:9444:75B1::20:10:x    Pi-x-E

:1          Pi-01-E
:4          Pi-04-E
:9          Pi-09-E
#:11         Pi-11-E
:19         Pi-19-E

### FDDB:9444:75B1::20:20:x    Pi-x-W

### FDDB:9444:75B1::20:30:x    Ubuntu-xx  ens18
:1          Ubuntu-01
:2          Ubuntu-02

### FDDB:9444:75B1::20:31:x    Ubuntu-xx  ens19
:1          Ubuntu-01
:2          Ubuntu-02

### FDDB:9444:75B1::20:40:x    Deb-xx  ens18
