#!/usr/bin/env python3

import sys
import collections
from omada import Omada

FIELDDEF = collections.OrderedDict([
	('name',        ('USERNAME',     25)),
	('ip',          ('IP ADDRESS',   16)),
	('mac',			('MAC',			 20)),
	('active',      ('STATUS',       12)),
	('networkName', ('SSID/NETWORK', 16)),
	('port',        ('AP/PORT',      30)),
	('activity',    ('ACTIVITY',     12)),
	('trafficDown', ('DOWNLOAD',     10)),
	('trafficUp',   ('UPLOAD',       10)),
	('uptime',      ('UPTIME',       16)),
])
"""
USERNAME                      IP ADDRESS      MAC                 STATUS      SSID/NETWORK    AP/PORT                       ACTIVITY    DOWNLOAD  UPLOAD    UPTIME
pi-07-E                       172.16.2.7      B8-27-EB-39-02-E9   CONNECTED   LAN             Sw-13  Cc-entertain Port 8    0.0 KB/s    112.4 GB  6.9 GB    99d 1:56:43


errorCode		string	Yes		Error code
result			object	Yes
id				string	Yes		client ID
mac				string	Yes		Client MAC Address
name			string	Yes		Client Name, alias
hostName		string			Host name, device name
vendor			string			Vendor
deviceType		string			Device Type: iphone, ipod,android,pc,printer,tv...
deviceCategory	string			Device Category: loT, TV, computer, phone...
osName			string			Device system version
ip				string			IP Address
wireless		boolean	Yes		true: Wireless device (connectDevType=ap)
								false: Not wireless device(connectDevType=switch or gateway)
connectDevType	string	Yes		"ap", "switch", "gateway"
connectType		integer	Yes		Connect type  0: wireless guest  1: wireless user  2: wired user
ssid			string			(Wireless)  SSID name
wifiMode		integer			(Wireless)  0: 11a  1: 11b  2: 11g  3: 11na  4: 11ng  5: 11ac  6: 11axa  7: 11axg
apName			string			(Wireless)  AP Name
apMac			string			(Wireless)  AP MAC Address
radioId			integer			(Wireless)  0: 2.4GHz  1: 5GHz-1  2: 5GHz-2 3: 6GHz

Enumeration: 0,1,2,3
channel			integer			(Wireless) Actual client channel
rxRate			integer			(Wireless) Uplink negotiation rate (Kbit/s)
txRate			integer			(Wireless) Downlink negotiation rate (Kbit/s)
powerSave		string			(Wireless)  true: Power save mode enabled
rssi			integer			(Wireless) Signal strength, unit: dBm
signalLevel		integer			(Wireless) Signal strength percentage, value range [0, 100]
signalRank		integer			(Wireless) Signal strength level, value range [0, 5]
switchMac		string			(Wired, connectDevType=switch)  Switch MAC address
switchName		string			(Wired, connectDevType=switch)  Switch name
gatewayMac		string			(Wired, connectDevType=gateway)  Gateway MAC Address
gatewayName		string			(Wired, connectDevType=gateway)  Gateway name
networkName		string			(Wired) Network name
dot1xIdentity	string			(Wired) 802.1x authentication identity
dot1xVlan		string			(Wired) Network name corresponding to the VLAN obtained by 802.1x D-VLAN
port			string			(Wired) Port ID
lagId			integer			(Wired) LAG ID. Exists only when the client is connected to a LAG
activity		integer	Yes		Real-time downlink rate (Byte/s)
trafficDown		integer	Yes		Downlink traffic (Byte)
downPacket		integer	Yes		Number of downstream packets
trafficUp		integer	Yes		Upstream traffic (Byte)
upPacket		integer	Yes		Number of upstream packets
uptime			integer	Yes		Up time (unit: s)
lastSeen		integer	Yes		Last found time, timestamp (ms)
authStatus		integer	Yes		Authentication status.
									0: CONNECTED // Access without any authentication method.
									1: PENDING // Access to Portal, but authentication failed.
									2: AUTHORIZED // Pass through portal, pass other authentication without portal.
									3: AUTH-FREE // No portal authentication required.
blocked			boolean	Yes		Whether the client is blocked
guest			boolean	Yes		(Wireless) Whether it is Guest (used to display the wireless Guest client icon)
active			boolean	Yes		Whether the client is active
manager			boolean	Yes		Whether it is the client currently being managed
ipSetting		object
├─ useFixedAddr	boolean	Yes		Whether to assign the specified IP address
├─ netId		string	Yes		Network ID
├─ ip			string	Yes		IP address
rateLimit		object
├─ enable		boolean	Yes		Whether to enable upstream and downstream traffic control
├─ rateLimitId	string	Yes		Bound Rate Limit Profile ID. It can be null, indicating Custom mode
├─ upEnable		boolean	Yes		Whether to enable upstream traffic control
├─ upUnit		integer	Yes		1: Kbps  2: Mbps
├─ upLimit		integer	Yes		Kbps: 1 - 10240000  Mbps: 1 - 10000
├─ downEnable	boolean	Yes		Whether to enable downstream traffic control
├─ downUnit		integer	Yes		1: Kbps  2: Mbps
├─ downLimit	integer	Yes		Kbps: 1 - 10240000  Mbps: 1 - 10000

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


def print_client(client):

	for key in client:
		if key == 'active':
			client[key] = format_status(client['active'])
		elif key == 'port':
			client[key] = format_port(client['switchName'], client['port'])
		elif key == 'activity':
			client[key] = format_size(client['activity'], 'B/s')
		elif key == 'trafficDown':
			client[key] = format_size(client['trafficDown'], 'B')
		elif key == 'trafficUp':
			client[key] = format_size(client['trafficUp'], 'B')
		elif key == 'uptime':
			client[key] = format_time(client['uptime'])
	if client['connectDevType'] == 'ap':
		client['networkName'] = client['ssid']
		client['port'] = client['apName']
	for key in FIELDDEF:
		text = client[key] if key in client else '--'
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
	for client in omada.getSiteClients():
		print_client(client)
	omada.logout()


if __name__ == '__main__':
	main()
