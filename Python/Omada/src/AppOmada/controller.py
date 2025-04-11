# Name:  dataController.py
# Updated: 2023-02-22

# The TP-Link Omada SDN controller

from dataclasses import dataclass, fields
import logging
logger = logging.getLogger(__name__)

controllerCount: int = 0


class DataClassUnpack:
    classFieldCache = {}

    @classmethod
    def instantiate(cls, classToInstantiate, argDict):
        if classToInstantiate not in cls.classFieldCache:
            cls.classFieldCache[classToInstantiate] = {
                f.name for f in fields(classToInstantiate) if f.init}

        fieldSet = cls.classFieldCache[classToInstantiate]
        filteredArgDict = {k: v for k, v in argDict.items() if k in fieldSet}
        return classToInstantiate(**filteredArgDict)


@dataclass
class Req:
    id: int
    description: str



class Controller():

    def controllerRecord():
        pass

    def controllerInfo(self, omada):
        """
        """
        for l_device in omada.getSiteDevices():
            logger.debug(f"Controller:     {l_device}")


class FetchData():
    """ This gathers all the data from the Omada SDN controller.
    """

    def __init__(self, omada):
        self.omada = omada
        logger.debug('fetch Data   %s ' % (self.omada))


### END DBK



req = DataClassUnpack.instantiate(
    Req, {"id": 123, "description": "hello", "data_a": ""})
print(req)

req = DataClassUnpack.instantiate(
    Req, {"id": 456, "description": "goodbye", "data_a": "my", "data_b": "friend"})
print(req)


@dataclass
class Req2:
    id: int
    description: str
    data_a: str


req2 = DataClassUnpack.instantiate(
    Req2, {"id": 123, "description": "hello", "data_a": "world"})
print(req2)

print("\nHere's a peek at the internals of DataClassUnpack:")
print(DataClassUnpack.classFieldCache)


# {
#     'site': {
#         'key': '6352bf36ba8c220ebd101513',
#         'omadacId': 'ad34197ceafee03ceb999a9668ed7683',
#         'primary': True,
#         'name': 'Default',
#         'region': 'United States',
#         'timeZone': 'America/New_York',
#         'scenario': 'Homelab',
#         'dst': {
#             'enable': False,
#             'start': {},
#             'end': {},
#             'status': False,
#             'startTime': 0,
#             'endTime': 0,
#             'nextStart': 0,
#             'nextEnd': 0,
#             'lastStart': 0,
#             'lastEnd': 0
#             }
#         },
#     'autoUpgrade': {'enable': False},
#     'mesh': {'meshEnable': True, 'autoFailoverEnable': True, 'defGatewayEnable': True, 'fullSector': True},
#     'speedTest': {'enable': False, 'interval': 120},
#     'alert': {'enable': False, 'delayEnable': True, 'delay': 60},
#     'remoteLog': {'enable': False, 'port': 514, 'moreClientLog': False},
#     'advancedFeature': {'enable': False},
#     'channelLimit': {'enable': False},
#     'beaconControl': {
#         'beaconInterval2g': 100,
#         'dtimPeriod2g': 1,
#         'rtsThreshold2g': 2347,
#         'fragmentationThreshold2g': 2346,
#         'beaconInterval5g': 100,
#         'dtimPeriod5g': 1,
#         'rtsThreshold5g': 2347,
#         'fragmentationThreshold5g': 2346,
#         'beaconInterval6g': 100,
#         'dtimPeriod6g': 1,
#         'rtsThreshold6g': 2347,
#         'fragmentationThreshold6g': 2346
#         },
#     'bandSteering': {
#         'enable': False,
#         'connectionThreshold': 30,
#         'differenceThreshold': 4,
#         'maxFailures': 5
#         },
#     'bandSteeringForMultiBand': {'mode': 0},
#     'airtimeFairness': {'enable2g': False, 'enable5g': False, 'enable6g': False},
#     'led': {'enable': True},
#     'deviceAccount': {'username': 'briank', 'password': "{{ login_password }}" },
#     'roaming': {
#         'fastRoamingEnable': False,
#         'aiRoamingEnable': False,
#         'dualBand11kReportEnable': False,
#         'forceDisassociationEnable': False
#         }
#     }
