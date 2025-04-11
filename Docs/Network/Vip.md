# Vip

[Back](Services.md)

Virtual IPs (VIP) are the heart of High Availability.
keepalived is the software used to imlement VIPs.

When the primary computer goes down, its loss is detected and the virtual IP is pointed to the backup computer.
When the primary computer comes back on line, its return is detected and the VIP moves back to the primary.

Configurations should be copied from the primary computer.

* Vip: 172.16.20.1   VI_1   #1
* Primary: pi-13-pp         vip-01  172.16.2.13
* Backup:  ubuntu-serv-02   vip-02  172.16.22.21


## Refs

* [Part 1](https://www.redhat.com/sysadmin/ha-cluster-linux)
* [Part 2](https://www.redhat.com/sysadmin/keepalived-basics)
* [Part 3](https://www.redhat.com/sysadmin/advanced-keepalived)
* [Man Page](https://www.keepalived.org/manpage.html)
* [IPVS](http://www.linuxvirtualserver.org/software/ipvs.html)
