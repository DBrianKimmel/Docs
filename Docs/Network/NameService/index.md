# NameService

Updated:  2025-07-05

I seem to have a lot of different OS distributions installed in my home.

In no particular order they include:
* Ubuntu (24.04 22.04, 20.04, 18.04)
* Debian (13, 12, 11, 10)
* Raspbian
* OpenSuse

I am also trying to use Ansible to maintain the whole mess.

## Split DNS

In computer networking, split-horizon DNS (also known as split-view DNS, split-brain DNS, or split DNS)
 is the facility of a Domain Name System (DNS) implementation to provide different sets of DNS information,
 usually selected by the source address of the DNS request.

This facility can provide a mechanism for security and privacy management by logical or physical
 separation of DNS information for network-internal access (within an administrative domain, e.g., company)
 and access from an unsecure, public network (e.g. the Internet).

Implementation of split-horizon DNS can be accomplished with hardware-based separation or by software solutions.
Hardware-based implementations run distinct DNS server devices for the desired access granularity within the networks involved.
Software solutions use either multiple DNS server processes on the same hardware or special server software with the built-in capability of discriminating access to DNS zone records.
The latter is a common feature of many server software implementations of the DNS protocol (cf. Comparison of DNS server software)
 and is sometimes the implied meaning of the term split-horizon DNS, since all other forms of implementation can be achieved
 with any DNS server software.

## Systemd

Systemd has indeed taken over from the old System V init.

Systemd has brought us a number of new network modules.

Netplan has taken over from NetworkManager.

systemd-resolvd has taken over from /etc/resolv.conf.

The challenge at this point (Feb 2024) is to Move the different distributions from their own, proprietary, manner of setting up the various services.

### Resolver

systemd-resolve is part of systemd-resolved, a network name resolution service.
It integrates with the broader systemd ecosystem to manage DNS, caching, and local hostname resolution.
