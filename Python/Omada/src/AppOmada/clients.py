# Name:  AppOmada  clients.py
# Updated: 2023-06-03
#
# Gather and save all the client info

# https://lidatong.github.io/dataclasses-json/

from typing import List

from dataclasses import dataclass, field
from dataclasses_json import dataclass_json, Undefined, CatchAll

import logging
logger = logging.getLogger('clients')
import json

import datetime
from datetime import datetime, timedelta

@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class clientData:
    """
    This is the common data
    {
    'mac': 'E4-54-E8-D8-98-FA',
    'name': 'Proxy-01 Alki',
    'deviceType': 'unknown',
    'ip': '172.16.1.54',
    'activity': 2257,
    'trafficDown': 26527569032,
    'trafficUp': 1881849139299,
    'uptime': 1710992,
    'lastSeen': 1685789019985,
    'authStatus': 0,
    'guest': False,
    'active': True,
    'manager': False,
    'downPacket': 255497383,
    'upPacket': 1271983721}


    'deviceType': 'unknown',
    'ip': '172.16.3.15',
    'activity': 179,
    'trafficDown': 1287056,
    'trafficUp': 1560802,
    'uptime': 10342,
    'lastSeen': 1685789792396,
    'authStatus': 0,
    'guest': False,
    'active': True,
    'manager': False,
    'downPacket': 21290,
    'upPacket': 21281
    }

    """
    name: str = field(default='DefaultName')
    hostName: str = field(default='DefaultHostname')
    mac: str = field(default='DefaultMac')
    ip: str = field(default='DefaultIp')
    connectType: int = field(default=0)
    connectDevType: str = field(default='None')
    lastSeen: int = field(default=0)
    uptime: int = field(default=0)
    deviceType: str = field(default='None')
    wireless: bool = field(default=False)
    activity: int = field(default=-999)
    trafficDown: int = field(default=-999)
    trafficUp: int = field(default=-999)
    authStatus: int = field(default=-999)
    downPacket: int = field(default=-999)
    upPacket: int = field(default=-999)
    guest: bool = field(default=False)
    active: bool = field(default=False)
    manager: bool = field(default=False)
    unknown_things: CatchAll = field(default='')

    def __str__(self):
        l_ret = 'Client Info:\n'
        l_ret += '\tName:       %s    %s\n' % (self.name, self.hostName)
        l_ret += '\tMac:        %s    %s\n' % (self.mac, self.ip)
        l_ret += '\tConnect:    %s    %s    %s\n' % (self.connectType, self.connectDevType, self.deviceType)
        l_ret += '\tLast Seen   %s\n' % (datetime.fromtimestamp(self.lastSeen/1000))
        l_ret += '\tUptime      %s\n' % (timedelta(seconds=self.uptime))
        #l_ret += '\tRest:       %s\n' % (self.unknown_things)
        return l_ret


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class connectAccessPoint:
    """

    'connectType': 1,
    'connectDevType': 'ap',
    'wireless': True,
    'ssid': 'PinkPoppyMain',
    'signalLevel': 100,
    'signalRank': 5,
    'wifiMode': 5,
    'apName': 'Ap-12 Garage',
    'apMac': '54-AF-97-C2-6D-E2',
    'radioId': 1,
    'channel': 149,
    'rxRate': 433300,
    'txRate': 433300,
    'powerSave': False,
    'rssi': -44,
    'activity': 179,
    'trafficDown': 1287056,
    'trafficUp': 1560802,
    'uptime': 10342,
    'lastSeen': 1685789792396,
    'authStatus': 0,
    'guest': False,
    'active': True,
    'manager': False,
    'downPacket': 21290,
    'upPacket': 21281
    }

    """
    name: str = field(default='Default')
    mac: str = field(default='Default')
    ssid: str = field(default='Default')
    rssi: int = field(default = 999)
    apName: str = field(default='A.P.xxx')
    apMac: str = field(default='A.P.xx:yy')
    signalLevel: int = field(default=-999)
    signalRank: int = field(default=-999)
    wifiMode: int = field(default=-999)
    radioId: int = field(default=-999)
    channel: int = field(default=-999)
    txRate: int = field(default=-999)
    rxRate: int = field(default=-999)
    powerSave: bool = field(default=False)
    unknown_things: CatchAll = field(default='')

    def __str__(self):
        l_ret = '\t** Access Point -----\n'
        l_ret += '\tName:       %s\n' % (self.name)
        l_ret += '\tMac:        %s\n' % (self.mac)
        l_ret += '\tSSID:       %s \t%s\n' % (self.ssid, self.apName)
        l_ret += '\tRssi:       %i\n' % (self.rssi)
        l_ret += '\tRest:       %s\n' % (self.unknown_things)
        return l_ret


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class connectSwitch:
    """
    {
    'connectType': 2,
    'connectDevType': 'switch',
    'wireless': False,
    'switchMac': '34-60-F9-EE-3A-69',
    'switchName': 'Sw-14  O-desk',
    'vid': 1,
    'networkName': 'LAN',
    'dot1xVlan': 0,
    'port': 7,
    'activity': 2257,
    'trafficDown': 26527569032,
    'trafficUp': 1881849139299,
    'uptime': 1710992,
    'lastSeen': 1685789019985,
    'authStatus': 0,
    'guest': False,
    'active': True,
    'manager': False,
    'downPacket': 255497383,
    'upPacket': 1271983721}
    """
    switchName: str = field(default='DefaultSwitchName')
    switchMac: str = field(default='DefaultMac')
    port: int = field(default = -1)
    vid: int = field(default = -1)
    networkName: str = field(default='NetName')
    dot1xVlan: int = field(default = -1)
    unknown_things: CatchAll = field(default='')

    def __str__(self):
        l_ret = '\t** Switch -----\n'
        l_ret += '\tName:       %s  %s\n' % (self.switchName, self.switchMac)
        l_ret += '\tPort:       %s\n' % (self.port)
        l_ret += '\tVlan:       %s\t%s\t%s\n' % (self.vid, self.networkName, self.dot1xVlan)
        l_ret += '\tRest:       %s\n' % (self.unknown_things)
        return l_ret


class FetchData():
    """ This gathers the client data from the Omada SDN controller.
    """

    def __init__(self, omada):
        self.omada = omada
        for j_client in omada.getSiteClients():
            result = clientData.from_dict(j_client)
            if result.connectType == 2: # Switch
                res_sw = connectSwitch.from_dict(result.unknown_things)
                logger.debug('Client Data   %s%s ' % (result, res_sw))
            elif result.connectType < 2: # 0=? 1=AP
                res_ap = connectAccessPoint.from_dict(result.unknown_things)
                logger.debug('Client Data   %s%s ' % (result, res_ap))
            else:
                logger.debug('Client Data   %s\n\tUNKNOWN ***** %s\n\t%s ' % (result, result.connectType, result.unknown_things))

### END DBK
