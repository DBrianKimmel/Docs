# IPv6 Addressing

[Back](index.md)

IPv6 addresses are classified by the primary addressing and routing methodologies common in networking: unicast addressing, anycast addressing, and multicast addressing.

A unicast address identifies a single network interface.
The Internet Protocol delivers packets sent to a unicast address to that specific interface.

An anycast address is assigned to a group of interfaces, usually belonging to different nodes.
A packet sent to an anycast address is delivered to just one of the member interfaces, typically the nearest host, according to the routing protocol's definition of distance.
Anycast addresses cannot be identified easily, they have the same format as unicast addresses, and differ only by their presence in the network at multiple points.
Almost any unicast address can be employed as an anycast address.

A multicast address is also used by multiple hosts that acquire the multicast address destination by participating in the multicast distribution protocol among the network routers.
A packet that is sent to a multicast address is delivered to all interfaces that have joined the corresponding multicast group.
IPv6 does not implement broadcast addressing.
Broadcast's traditional role is subsumed by multicast addressing to the all-nodes link-local multicast group ff02::1.
However, the use of the all-nodes group is not recommended, and most IPv6 protocols use protocol-specific link-local multicast groups to avoid disturbing every interface on a given network.

## Hurricane Tunnels for IPv6

[Hurricane](https://tunnelbroker.net)
Use Miami, Fl  209.51.161.58

* Be sure omada controller allows "ping from wan" by unchecking the box.
* Create Tunnel.
* Log out and then log back in to see the newly created tunnel.

Tunnel ID: 978617
Creation Date:Jun 15, 2025
Description:
IPv6 Tunnel Endpoints
Server IPv4 Address:    209.51.161.58
Server IPv6 Address:    2001:470:4:1c7::1/64
Client IPv4 Address:    35.136.99.45
Client IPv6 Address:    2001:470:4:1c7::2/64
Routed IPv6 Prefixes
Routed /64:             2001:470:5:1c7::/64
Routed /48:             2001:470:db58::/48
DNS Resolvers
Anycast IPv6 Caching Nameserver:    2001:470:20::2
Anycast IPv4 Caching Nameserver:    74.82.42.42
DNS over HTTPS / DNS over TLS:      ordns.he.net

### Unique local address format

Unique local addresses are addresses analogous to IPv4 private network addresses.

|bits |7|1|40|16|64|
|---- |----- |-|------|--------|:----|
|field|prefix|L|random|subnet ID|interface identifier|

The prefix field contains the binary value 1111110.
The L bit is one for locally assigned addresses; the address range with L set to zero is currently not defined.
The random field is chosen randomly once, at the inception of the /48 routing prefix.

A link-local address is also based on the interface identifier, but uses a different format for the network prefix.

### Link-local address format

|bits|10|54|64|
|-----|------|--|--|
|field|prefix|zeroes|interface identifier|

The prefix field contains the binary value 1111111010.
The 54 zeroes that follow make the total network prefix the same for all link-local addresses (fe80::/64 link-local address prefix), rendering them non-routable.

### Multicast address format

Multicast addresses are formed according to several specific formatting rules, depending on the application.

General multicast address format

|bits|8|4|4|112|
|-----|------|---|-|-|
|field|prefix|flg|sc|group ID|

For all multicast addresses, the prefix field holds the binary value 11111111.

Currently, three of the four flag bits in the flg field are defined;[1] the most-significant flag bit is reserved for future use.

Multicast address flags

|bit|flag|Meaning when 0|Meaning when 1|
|-|-|-|-|
|8|reserved|reserved|reserved|
|9|R (Rendezvous)[4]|Rendezvous point not embedded|Rendezvous point embedded|
|10|P (Prefix)|Without prefix information|Address based on network prefix|
|11|T (Transient)|Well-known multicast address|Dynamically assigned multicast address|

The four-bit scope field (sc) is used to indicate where the address is valid and unique.

In addition, the scope field is used to identify special multicast addresses, like solicited node.

Solicited-node multicast address format

|bits|8|4|4|79|9|24|
|----|---|---|---|---|---|---|
|field|prefix|flg|sc|zeroes|ones|unicast address|

The sc(ope) field holds the binary value 0010 (link-local). Solicited-node multicast addresses are computed as a function of a node's unicast or anycast addresses. A solicited-node multicast address is created by copying the last 24 bits of a unicast or anycast address to the last 24 bits of the multicast address.

Unicast-prefix-based multicast address format

|bits|8|4|4|4|4|8|64|32|
|-----|---|---|---|---|---|---|---|---|
|field|prefix|flg|sc|res|riid|plen|network prefix|group ID|

Link-scoped multicast addresses use a comparable format.

Multicast

For multicast addresses, the four least-significant bits of the second address octet (ff0s::) identify the address scope, i.e. the domain in which the multicast packet should be propagated.

Predefined and reserved scopes are:

Scope values

|Value|Scope name|Notes|
|-----|------------|:-----|
|0x0|reserved||
|0x1|interface-local|Interface-local scope spans only a single interface on a node, and is useful only for loopback transmission of multicast.|
|0x2|link-local|Link-local scope spans the same topological region as the corresponding unicast scope.|
|0x3|realm-local|Realm-local scope is defined as larger than link-local, automatically determined by network topology and must not be larger than the following scopes.|
|0x4|admin-local|Admin-local scope is the smallest scope that must be administratively configured, i.e., not automatically derived from physical connectivity or other, non-multicast-related configuration.|
|0x5|site-local|Site-local scope is intended to span a single site belonging to an organization.|
|0x8|organization-local|Organization-local scope is intended to span all sites belonging to a single organization.|
|0xe|global|Global scope spans all reachable nodes on the Internet – it is unbounded.|
|0xf|reserved||

All other scopes are unassigned and available to administrators for defining additional regions.
