#!/usr/bin/env python3

import sys
import collections
from omada import Omada

FIELDDEF = collections.OrderedDict([
	('name',        ('NETWORKNAME',     30)),
	('ip',          ('IP ADDRESS',   16)),
	('active',      ('STATUS',       12)),
	('networkName', ('SSID/NETWORK', 16)),
	('port',        ('AP/PORT',      30)),
	('activity',    ('ACTIVITY',     12)),
	('trafficDown', ('DOWNLOAD',     10)),
	('trafficUp',   ('UPLOAD',       10)),
	('uptime',      ('UPTIME',       16)),
])

"""
├─ data	object []

item Type: object
├─ id	            string
├─ site	            string
├─ name	            string			Name, type: string (1-63 ASCII characters)
├─ purpose	        string			Purpose, type: string ("interface"/"vlan"), Fixed
├─ allLan	        string	Yes		Available when Gateway is adopted. True means all LAN.
├─ interfaceIds	    string []		Interface ID, obtained from API 1.1.6, LAN Interfaces, only effective for "interface"

item Type:          string
├─
├─ vlan	            number			VLAN ID, type: int (2-4094), please check the VLAN parameter
├─ gatewaySubnet	string
├─ dhcpSettings	    object
├─ enable	        boolean			DHCP server,type:Boolean
├─ ipaddrStart	    string			DHCP Range Start, type: string
├─ ipaddrEnd	    string			DHCP Range End, type: string
├─ ipRangeStart	    number			Long value is decided by the starting IP in the LAN IP range of gateway or subnet.
                                        It is used to check whether the IP ranges of LANs are overlapped.
├─ ipRangeEnd	    number			Long value is decided by the ending IP in the LAN IP range of gateway or subnet.
                                        It is used to check whether the IP ranges of LANs are overlapped.
├─ dhcpns	        string			DHCP Name Server, type: string ("auto"/"manual")
├─ priDns	        string			Primary DHCP Name Server, type: string, only effective for "manual"
├─ sndDns	        string			Secondary DHCP Name Server, type: string, only effective for "manual"
├─ leasetime	    integer			 Lease Time (min(s)), type: int (2-2880, default: 120)
├─ gateway	        string			DHCP Gateway IP, type: string (not passed when it is "auto")
├─ hostIP	        string			(deprecated)DHCP Omada Controller, type: string, Optional
├─ option60	        string			Option 60, type: string (0-50 ASCII characters), Optional
├─ option66	        string			The address you entered follows the rule as domain address.
├─ option138	    string			Option 138, type: string IP
├─ igmpSnoopEnable	boolean			IGMP Snooping,type:Boolean
├─ dhcpGuard	    object
├─ enable	        boolean			DHCP Guarding, type:Boolean
├─ dhcpSvr1	        string			DHCP Server 1, type: string, effective only when (enable == 1)
├─ dhcpSvr2	        string			DHCP Server 2, type: string, effective only when (enable == 1)
├─ portal	        boolean			boolean
├─ accessControlRule	boolean			boolean
├─ rateLimit	    boolean			boolean
├─ primary	        boolean			Whether it is the default, the delete button is not displayed by default
├─ lanNetworkIpv6Config	object		IPv6  LAN Config entity class:
                                        1. When the device firmware does not support IPv6 (subject to the return of the
                                            checkWanLanStaus interface), the entity class is null, and the front-end does not display the IPv6 configuration page;
                                        2. When the entity class is not null while the field enable is 0,
                                            it means that the device supports IPv6 but is not activated;
                                        3. When the LAN purpose field is vlan, IPv6 configuration is not supported,
                                            and the front end does not display the IPv6 configuration page
├─ proto	        string			IPv6 interface type of the LAN， "dhcpv6":DHCPv6, "slaac":SLAAC+Stateless DHCP, "rdnss":SLAAC+RDNSS
├─ enable	        integer			IPv6 enable, 0:Disable(Default), 1:Enable, 0 when proto is "none", 1 for other options
├─ dhcpv6	        object			The network protocol of the LAN port: DHCPv6
├─ gateway	        string			Gateway IPv6
├─ subnet	        integer			Netmask IPv6
├─ ipaddrStart	    string			DHCP Range Start, type: string
├─ ipaddrEnd	    string			DHCP Range End, type: string
├─ ipRangeStart	    string			Long value is decided by the starting IP in the LAN IP range of gateway or subnet.
                                        It is used to check whether the IP ranges of LANs are overlapped.
├─ ipRangeEnd	    string			Long value is decided by the ending IP in the LAN IP range of gateway or subnet.
                                        It is used to check whether the IP ranges of LANs are overlapped.
├─ leasetime	    integer			Lease Time (min(s)), type: int (1-11520)
├─ dnsv6	        string			DHCP Name Server, type: string ("auto"/"manual")
├─ priDns	        string			Primary DHCP Name Server, type: string, only effective for "manual"
├─ sndDns	        string			Secondary DHCP Name Server, type: string, only effective for "manual"
├─ slaac	        object			The network protocol of the LAN port: SLAAC
├─ preType	        integer			Prefix type，0：manual；1：get from PD
├─ prefix	        string			address prefix
├─ portUuid	        string			Port ID of the WAN port
├─ preId	        integer			prefix id, 0-127
├─ dnsv6	        string			DHCP Name Server, type: string ("auto"/"manual")
├─ priDns	        string			Primary DHCP Name Server, type: string, only effective for "manual"
├─ sndDns	        string			Secondary DHCP Name Server, type: string, only effective for "manual"
├─ rdnss	        object			The network protocol of the LAN port: RDNSS
├─ preType	        integer			Prefix type，0：manual；1：get from PD
├─ prefix	        string			Address prefix
├─ portUuid	        string			Port ID of the WAN port
├─ preId	        integer			prefix id, 0-127
├─ dnsv6	        string			DHCP Name Server, type: string ("auto"/"manual")
├─ priDns	        string			Primary DHCP Name Server, type: string, only effective for "manual"
├─ sndDns	        string			Secondary DHCP Name Server, type: string, only effective for "manual"
├─ passthrough	    object			The network protocol of the LAN port: passthrough
├─ portUuid	        string			Port ID of the WAN port

"""


def format_status(active):
	return 'CONNECTED' if active else '--'


def format_port(switch, port):
	return f'{switch} Port {port}'


def format_size(size, suffix='B'):
	for unit in ['K', 'M', 'G', 'T', 'P', 'E', 'Z']:
		size /= 1000.0
		if abs(size) < 1000.0:
			return f'{size:.1f} {unit}{suffix}'
	return f'{size:.1f} Y{suffix}'


def format_time(time):
	d = time // (3600 * 24)
	h = time // 3600 % 24
	m = time % 3600 // 60
	s = time % 3600 % 60
	if d > 0:
		return f'{d}d {h}:{m:02d}:{s:02d}'
	if h > 0:
		return f'{h}:{m:02d}:{s:02d}'
	if m > 0:
		return f'{m:02d}:{s:02d}'
	if s > 0:
		return f'{s:02d}'
	return '--'


def print_header():

	if sys.stdout.isatty():
		sys.stdout.write('\33[1m')

	for key in FIELDDEF:
		text, width = FIELDDEF[key]
		sys.stdout.write(text.ljust(abs(width)))

	if sys.stdout.isatty():
		sys.stdout.write('\33[0m')

	sys.stdout.write('\n')


def print_network(network):
    """
    """

    print("Getting Network.")

    for key in network:

        if key == 'active':
            network[key] = format_status(network['active'])

        elif key == 'port':
            network[key] = format_port(network['switchName'], network['port'])

        elif key == 'activity':
            network[key] = format_size(network['activity'], 'B/s')

        elif key == 'trafficDown':
            network[key] = format_size(network['trafficDown'], 'B')

        elif key == 'trafficUp':
            network[key] = format_size(network['trafficUp'], 'B')

        elif key == 'uptime':
            network[key] = format_time(network['uptime'])

    if network['connectDevType'] == 'ap':
        network['networkName'] = network['ssid']
        network['port'] = network['apName']

    for key in FIELDDEF:

        text = network[key] if key in network else '--'
        if not isinstance(text, str):
            text = str(text)

        width = FIELDDEF[key][1]

        if len(text) >= abs(width):
            text = text[0:abs(width)-4] + '... '
        elif width > 0:
            text = text.ljust(abs(width))
        else:
            text = text.rjust(abs(width)-1)

        sys.stdout.write(text)

    sys.stdout.write('\n')


def main():
	omada = Omada()
	omada.login()

	print_header()

	for network in omada.getLanNetworks():
		print_network(network)

	omada.logout()


if __name__ == '__main__':
	main()
