# Name:  AppOmada  devices.py
# Updated: 2023-05-29

# https://pypi.org/project/dataclasses-json/
# https://github.com/lidatong/dataclasses-json/
# https://docs.python.org/3/library/dataclasses.html

from typing import List
from dataclasses import dataclass
from dataclasses_json import dataclass_json
from dataclasses_json import Undefined, CatchAll
import logging
logger = logging.getLogger('devices')
import json
from dataclasses import dataclass, field, fields


class DataClassUnpack:
    """ Unpacks a json object into a passed in dataclass.

    Returns:
        _type_: _description_
    """
    classFieldCache = {}

    @classmethod
    def instantiate(cls, classToInstantiate, argDict):
        if classToInstantiate not in cls.classFieldCache:
            cls.classFieldCache[classToInstantiate] = {
                f.name for f in fields(classToInstantiate) if f.init}
        fieldSet = cls.classFieldCache[classToInstantiate]
        filteredArgDict = {k: v for k, v in argDict.items() if k in fieldSet}
        return classToInstantiate(**filteredArgDict)


#@dataclass_json
@dataclass
class deviceModelData():
    model: str = field(default='ER605')
    compoundModel: str = field(default='ER605 v1.0')
    showModel: str = field(default='ER605 v1.0')
    modelVersion: str = field(default='1.0',)
    hwVersion: str = field(default='ER605 v1.0')
    unknown_things: CatchAll = field(default='')


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class deviceGwData:
    sn: str = field(default='Y225079000208')
    loopbackNum: int = field(default=0)
    loop: str = field(default='')
    poeRemain: float = field(default=62.0)
    fanStatus: int = field(default=2)
    poeSupport: bool = field(default=True)
    unknown_things: CatchAll = field(default='')

    def __str__(self):
        l_ret = '\tGateway *****\n'
        l_ret += '\tloopbackNum \t%s\n' % (self.loopbackNum)
        l_ret += '\tLoop: \t%s\n' % (self.loop)
        l_ret += '\tPoeSupport: \t%s\n' % (self.poeSupport)
        l_ret += '\tPoeRemain: \t%s\n' % (self.poeRemain)
        l_ret += '\tUnKnown: \t%s\n' % (self.unknown_things)
        return l_ret


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class deviceSwData:
    sn: str = field(default='Y225079000208')
    loopbackNum: int = field(default=0)
    loop: str = field(default='')
    poeRemain: float = field(default=62.0)
    fanStatus: int = field(default=2)
    poeSupport: bool = field(default=True)
    unknown_things: CatchAll = field(default='')

    def __str__(self):
        l_ret = '\t--Switch *****\n'
        l_ret += '\tloopbackNum \t%s\n' % (self.loopbackNum)
        l_ret += '\tLoop: \t%s\n' % (self.loop)
        l_ret += '\tPoeSupport: \t%s\n' % (self.poeSupport)
        l_ret += '\tPoeRemain: \t%s\n' % (self.poeRemain)
        l_ret += '\tUnKnown: \t%s\n' % (self.unknown_things)
        return l_ret


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class deviceAp:
    """ a dict of ? for an AP
    """
    support5g: bool = field(default=True)
    support5g2: bool = field(default=False)
    support6g: bool = field(default=False)
    support11ac: bool = field(default=True)
    supportLag: bool = field(default=False)
    supportMesh: int = field(default=1)
    customizeRegion: int = field(default=841)
    minPower2G: int = field(default=4)
    maxPower2G: int = field(default=25)
    minPower5G: int = field(default=4)
    maxPower5G: int =field(default=25)
    supportChannelLimit: bool = field(default=False)
    supportDfs: int = field(default=0)
    supportRoaming: int = field(default=1)
    unknown_things: CatchAll = field(default='')

    def __str__(self):
        l_ret = '\tAP *****\n'
        l_ret += '\t5g:  \t%s\n' % (self.support5g)
        l_ret += '\t5g2: \t%s\n' % (self.support5g2)
        l_ret += '\t6g:  \t%s\n' % (self.support6g)
        l_ret += '\tUnKnown: \t%s\n' % (self.unknown_things)
        return l_ret


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class devCap:
    unknown_things: CatchAll = field(default='')


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class bssids:
    unknown_things: CatchAll = field(default='')


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class radioSetting2g:
    unknown_things: CatchAll = field(default='')


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class radioSetting5g:
    unknown_things: CatchAll = field(default='')


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class wp2g:
    # 'wp2g': {'actualChannel': '11  / 2462MHz', 'maxTxRate': 573, 'txPower': 25, 'region': 841, 'bandWidth': '20/40MHz', 'rdMode': 'b/g/n/ax mixed', 'txUtil': 10, 'rxUtil': 4, 'interUtil': 1},
    unknown_things: CatchAll = field(default='')


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class wp5g:
    # actualChannel': '40  / 5200MHz',
    # 'maxTxRate': 1201,
    # 'txPower': 25,
    # 'region': 841,
    # 'bandWidth': '20/40/80MHz',
    # 'rdMode': 'a/n/ac/ax mixed',
    # 'txUtil': 2,
    # 'rxUtil': 3,
    # 'interUtil': 1
    unknown_things: CatchAll = field(default='')


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class deviceApData:
    # {'location': {'located': False},
    wirelessLinked: bool = field(default=False)
    #deviceAp: dict [deviceAp]
    # 'devCap': {'supportPa': 0, 'meshChainNum': 2, 'supportOFDMA2g': True, 'supportOFDMA5g': True, 'supportMeshPriority': False, 'supportL3Access': False},
    # 'wlanGroup': 'Default',
    unknown_things: CatchAll = field(default='')


class bssids:
    pass


# 'override': '0/3',
    # 'bssids': ['54-AF-97-C2-59-82', '5A-AF-97-C2-59-82', '5E-AF-97-C2-59-82', '54-AF-97-C2-59-83', '5A-AF-97-C2-59-83', '62-AF-97-C2-59-83'],
    # 'radioSetting2g': {
    #     'radioEnable': True, 'channelWidth': '4', 'channel': '0', 'txPower': 25, 'txPowerLevel': 2},
    # 'radioSetting5g': {'radioEnable': True, 'channelWidth': '6', 'channel': '0', 'txPower': 25, 'txPowerLevel': 2},
    # 'wp2g': {'actualChannel': '11  / 2462MHz', 'maxTxRate': 573, 'txPower': 25, 'region': 841, 'bandWidth': '20/40MHz', 'rdMode': 'b/g/n/ax mixed', 'txUtil': 10, 'rxUtil': 4, 'interUtil': 1},
    # 'wp5g': {'actualChannel': '40  / 5200MHz', 'maxTxRate': 1201, 'txPower': 25, 'region': 841, 'bandWidth': '20/40/80MHz', 'rdMode': 'a/n/ac/ax mixed', 'txUtil': 2, 'rxUtil': 3, 'interUtil': 1},
    # 'txRate': 460539,
    # 'rxRate': 10201,
    # 'clientNum2g': 2,
    # 'clientNum5g': 6,
    # 'clientNum5g2': 0,
    # 'clientNum6g': 0,
    # 'userNum': 8,
    # 'guestNum': 0,
    # 'hop': 0,
    # 'downlink': 0,
    anyPoeEnable: bool = field(default=False)
    unknown_things: CatchAll = field(default='')


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass()
class deviceData():
    """ Every device has this info.
    """
    type: str = field(default='Type')
    mac: str = field(default='Mac')
    name: str = field(default='Router-03')
    model: str = field(default='Model')
    compoundModel: str = field(default='cModel')
    showModel: str = field(default='sModel')
    modelVersion: str = field(default='Vers',)
    firmwareVersion: str = field(default='Firm')
    version: str = field(default='1.2.1')
    hwVersion: str = field(default='ER605 v1.0')
    ip: str = field(default='IP')
    uptime: str = field(default='U[]')
    uptimeLong: int = field(default=9337125)
    lastSeen: int = field(default=1676227844054)

    statusCategory: int = field(default=1)
    status: int = field(default=14)
    adoptFailType: int = field(default=-1)
    needUpgrade: bool = field(default=False)
    fwDownload: bool = field(default=False)
    cpuUtil: int = field(default=25)
    memUtil: int = field(default=50)
    download: int = field(default=1710294421180)
    upload: int = field(default=75026920688)
    site: str = field(default='Site')
    clientNum: int = field(default=0)
    compatible: int = field(default=0)
    locateEnable: bool = field(default=False)
    combinedGateway: bool = field(default=False)
    licenseStatusStr: str = field(default='-')
    unknown_things: CatchAll = field(default='')

    def __str__(self):
        l_ret = '\tDevice Info:\n'
        l_ret += '\tType:       %s    %s\n' % (self.type, self.name)
        l_ret += '\tModel:      %s\n' % (self.showModel)
        l_ret += '\tVersion:    %s\n' % (self.version)
        l_ret += '\tMac:        %s\n' % (self.mac)
        l_ret += '\tIPv4:       %s\n' % (self.ip)
        l_ret += '\tUpTime:     %s\n' % (self.uptime)
        l_ret += '\tLastSeen:   %s\n' % (self.lastSeen)
        l_ret += '\tUnKnown:    %s\n' % (self.unknown_things)
        return l_ret

class FetchData():
    """ This gathers all the data from the Omada SDN controller.
    """

    def __init__(self, omada):
        self.omada = omada
        for j_device in omada.getSiteDevices():
            result = deviceData.from_dict(j_device)
            #logger.debug('\n\tDevice Data - unpacked  %s\n' % result)
            if result.type == 'switch':
                res_sw = deviceSwData.from_dict(result.unknown_things)
                logger.debug('\nSwitch: %s\n%s\n' % (result, res_sw))
            elif result.type == 'ap':
                res_ap = deviceApData.from_dict(result.unknown_things)
                logger.debug('\nAccess Point: %s\n%s\n' % (result, res_ap))
            elif result.type == 'gateway':
                res_gw = deviceGwData(result.unknown_things)
                logger.debug('\nGateway:  %s\n%s\n' % (result, res_gw))
            else:
                logger.debug('\nUnknown Type: %s\n%s\n' % (result.type, result.unknown_things))

"""
# {'type': 'gateway',
#  'mac': '10-27-F5-E7-79-67',.
#  'name': 'Router-03',
#  'model': 'ER605',
#  'compoundModel': 'ER605 v1.0',
#  'showModel': 'ER605 v1.0',
#  'modelVersion': '1.0',
#  'firmwareVersion': '1.2.1 Build 20220512 Rel.76748',
#  'version': '1.2.1',
#  'hwVersion': 'ER605 v1.0',
#  'ip': '172.16.252.1',
#     'uptime': '116day(s) 21h 42m 34s',
#  'uptimeLong': 10100554,
#  'statusCategory': 1,
#  'status': 14,
#  'adoptFailType': -1,
#  'lastSeen': 1676991276320,
#  'needUpgrade': False,
#  'fwDownload': False,
#  'cpuUtil': 26,
#  'memUtil': 55,
#  'download': 1960930886017,
#  'upload': 83927743186,
#  'site': '6352bf36ba8c220ebd101513',
#  'clientNum': 0,
#  'compatible': 0,
#  'locateEnable': False,
#  'combinedGateway': False,
#  'licenseStatusStr': '-'
# }
"""
"""
###
# 'type': 'switch',
# 'mac': '14-EB-B6-CE-DD-CF',
# 'name': 'Sw-17  G-Rack-03',
# 'model': 'TL-SG2428P',
# 'compoundModel': 'TL-SG2428P v2.0',
# 'showModel': 'TL-SG2428P v2.0',
# 'modelVersion': '2.0',
# 'firmwareVersion': '2.0.6 Build 20221130 Rel.42340',
# 'version': '2.0.6',
# 'hwVersion': '2.0',
# 'ip': '172.16.252.57',
# 'uptime': '42day(s) 23h 19m 32s',
# 'uptimeLong': 3712772,
# 'statusCategory': 1,
# 'status': 14,
# 'adoptFailType': -1,
# 'lastSeen': 1676227848372,
# 'needUpgrade': False,
# 'fwDownload': False,
# 'cpuUtil': 15,
# 'memUtil': 47,
# 'download': 21682212387471,
# 'upload': 21582013607630,
# 'site': '6352bf36ba8c220ebd101513',
# 'location': {'located': False},
# 'clientNum': 18,
# 'compatible': 0,
# 'locateEnable': False,
# 'sn': '22212J8000648',
# 'combinedGateway': False,
# 'loopbackNum': 0,
# 'loop': '',
# 'poeRemain': 226.199997,
# 'fanStatus': 0,
# 'poeSupport': True,
# 'licenseStatusStr': '-'
"""
"""
###
# 'type': 'ap',
# 'mac': '54-AF-97-C2-6D-E2',
# 'name': 'Ap-12',
# 'model': 'EAP620 HD',
# 'compoundModel': 'EAP620 HD(US) v3.0',
# 'showModel': 'EAP620 HD(US) v3.0',
# 'modelVersion': '3.0',
# 'firmwareVersion': '1.0.1 Build 20220119 Rel. 76276',
# 'version': '1.0.1',
# 'hwVersion': '3.0',
# 'ip': '172.16.252.12',
# 'uptime': '42day(s) 23h 19m 5s',
# 'uptimeLong': 3712745,
# 'statusCategory': 1,
# 'status': 14,
# 'adoptFailType': -1,
# 'lastSeen': 1676227846989,
# 'needUpgrade': False,
# 'fwDownload': False,
# 'cpuUtil': 1,
# 'memUtil': 34,
# 'download': 34411594245,
# 'upload': 15139484351,
# 'site': '6352bf36ba8c220ebd101513',
# 'location': {'located': False},
# 'clientNum': 5,
# 'compatible': 0,
# 'locateEnable': False,
# 'combinedGateway': False,
# 'wirelessLinked': False,
# 'deviceMisc': {
#     'support5g': True,
#     'support5g2': False,
#     'support6g': False,
#     'support11ac': True,
#     'supportLag': False,
#     'supportMesh': 1,
#     'customizeRegion': 841,
#     'minPower2G': 4,
#     'maxPower2G': 25,
#     'minPower5G': 4,
#     'maxPower5G': 25,
#     'supportChannelLimit': False,
#     'supportDfs': 0,
#     'supportRoaming': 1
#     },
    # 'devCap': {
    #     'supportPa': 0,
    #     'meshChainNum': 2,
    #     'supportOFDMA2g': True,
    #     'supportOFDMA5g': True,
    #     'supportMeshPriority': False,
    #     'supportL3Access': False
    #     },
# 'wlanGroup': 'Default',
# 'override': '0/3',
# 'bssids': ['54-AF-97-C2-6D-E2', '5A-AF-97-C2-6D-E2', '5E-AF-97-C2-6D-E2', '54-AF-97-C2-6D-E3', '5A-AF-97-C2-6D-E3', '62-AF-97-C2-6D-E3'],
# 'radioSetting2g': {'radioEnable': True, 'channelWidth': '4', 'channel': '0', 'txPower': 25, 'txPowerLevel': 2},
# 'radioSetting5g': {'radioEnable': True, 'channelWidth': '6', 'channel': '0', 'txPower': 25, 'txPowerLevel': 2},
# 'wp2g': {'actualChannel': '6   / 2437MHz', 'maxTxRate': 573, 'txPower': 25, 'region': 841, 'bandWidth': '20/40MHz', 'rdMode': 'b/g/n/ax mixed', 'txUtil': 7, 'rxUtil': 2, 'interUtil': 0},
# 'wp5g': {'actualChannel': '40  / 5200MHz', 'maxTxRate': 1201, 'txPower': 25, 'region': 841, 'bandWidth': '20/40/80MHz', 'rdMode': 'a/n/ac/ax mixed', 'txUtil': 2, 'rxUtil': 2, 'interUtil': 0},
# 'txRate': 2870,
# 'rxRate': 112,
# 'clientNum2g': 3,
# 'clientNum5g': 2,
# 'clientNum5g2': 0,
# 'clientNum6g': 0,
# 'userNum': 5,
# 'guestNum': 0,
# 'hop': 0,
# 'downlink': 0,
# 'anyPoeEnable': False,
# 'licenseStatusStr': '-'
"""

    ### END DBK
