# Subnets

[Back](index.md)

The entire house uses the 172.16/16 network

The network originally was 172.16.0.0/19 and this remains as the Administrative Network / Vlan.

* 0.0                   /16   0.0
  * 0.0                 /17   128.0
    * 0.0               /18   192.0
      * 0.0             /19   224.0
        * 0.0           /20   240.0
          * 0.0         /21   248.0
            * 9.0       /22   252.0
              * 0.0     /23   254.0
                * 0.0   /24   255.0
                * 1.0   /24   255.0
              * 2.0     /23   254.0
            * 4.0       /22   252.0
          * 8.0         /21   248.0
        * 16.0          /20   240.0
      * 32.0            /19   224.0
    * 64.0              /18   192.0
  * 128.0               /17   128.0

## 172.16

* 172.16.0.0/16         The entire private network for pink poppy
  * 172.16.0.0/19       The Admin subnet
    * 172.16.0.0/24     The network equipment subnet
      * 172.16.0.1      omada gateway (605)
      * 172.16.0.3      Unifi control key
      * 172.16.0.4      Omada control box (OC-200)
      * 172.16.0.5      Unifi gateway (unused)
      * 172.16.0.7      Unifi ap-01
      * 172.16.0.9      xxx
      * 172.16.0.11     xxx
      * 172.16.0.13     xxx
      * 172.16.0.15     xxx
      * 172.16.0.17     xxx
      * 172.16.0.19     xxx
      * 172.16.0.21     xxx
  * 172.16.32.0/19      The Guest subnet
  * 172.16.64.0/20      The Guest
  * 172.16.80.0/20      The
  * 172.16.96.0/19      The
  * 172.16.128.0/19     The
  * 172.16.160.0/19
  * 172.16.192.0/19
  * 172.16.224.0/20
  * 172.16.240.0/21
    * 172.16.248.0/22       VPN Linode
      * 172.16.252.0/24 (23)  Network control
        * 172.16.253.0/24
      * 172.16.254.0/24 (23)
        * 172.16.255.0/24
