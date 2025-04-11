# Configuring IP Addresses

## Raspberry Pi

### Configuration Buster (10)

1. /etc/dhcpc.conf
2. /etc/network/interfaces
3. /etc/netplan/00-xxx.yaml

* NetworkManager.service

### Configuration Bullseye (11)

### Configuration Bookworm (12)

dhcpd.conf is gone (YEA!!!).

Now uses NetworkManager (nmcli).

* [Ref](https://www.raspberrypi.com/documentation/computers/configuration.html#assign-a-static-ip-address)

```bash
# Display the current configuration
sudo nmcli -p connection show

# Displays the following
======================================
  NetworkManager connection profiles
======================================
NAME                UUID                                  TYPE      DEVICE
------------------------------------------------------------------------------------------------------------------
PinkPoppyMain       ff1eebbc-0b18-402d-ac1f-9264b0369138  wifi      wlan0
lo                  39522451-8b9b-4cb7-9505-fef8e7ed2102  loopback  lo
Wired connection 1  15ef6a14-86da-3ecf-a2b8-8e81ede05ca2  ethernet  --
***********

# Set the static Ethernet configuration.
sudo nmcli connection modify "Wired connection 1" ipv4.addresses 10.87.1.48/16 ipv4.method manual
sudo nmcli connection modify "Wired connection 1" ipv4.gateway 10.87.1.1
sudo nmcli connection modify "Wired connection 1" ipv4.dns "{{ local_dns }}, 1.1.1.2, 8.8.8.8"
sudo nmcli connection down   "Wired connection 1" && sudo nmcli connection up "Wired connection 1"

# Set the static WiFi configuration.
sudo nmcli connection modify "PinkPoppyMain" ipv4.addresses 10.87.2.48/16 ipv4.method manual
sudo nmcli connection modify "PinkPoppyMain" ipv4.gateway 10.87.1.1
sudo nmcli connection modify "PinkPoppyMain" ipv4.dns "{{ local_dns }}, 1.1.1.2, 8.8.8.8"
sudo nmcli connection down   "PinkPoppyMain" && sudo nmcli connection up "PinkPoppyMain"
```

## Ubuntu

* /etc/netplan/00-xxx.yaml

## Debian
