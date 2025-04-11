# Name:  AppOmada  login.py
# Updated: 2023-06-01

# Gather and save all the login info

from typing import List

from dataclasses import dataclass, field
import json

import logging
logger = logging.getLogger('login')


@dataclass
class siteSettingsData():
    key: str = field(default='key')
    omadacId: str = field(default='id')
    primary: bool = field(default=True)
    name: str = field(default='Default')
    region: str = field(default='United States')
    # timeZone: str # 'America/New_York'
    # scenario: str # 'Homelab'

    def __str__(self):
        l_ret = '\nSettings:\n'
        # l_ret += '\tKey: %-32s--dbk\n' % (self.key)
        l_ret += '\tomadacId: %s\n' % (self.omadacId)
        l_ret += '\tPrimary: %s\n' % (self.primary)
        l_ret += '\tName: %s\n' % (self.name)
        return l_ret

"""
#     'dst': {
#         'enable': False,
#         'start': {},
#         'end': {},
#         'status': False,
#         'startTime': 0,
#         'endTime': 0,
#         'nextStart': 0,
#         'nextEnd': 0,
#         'lastStart': 0,
#         'lastEnd': 0
#         }
#     },
#     'autoUpgrade': {'enable': False},
#     'mesh': {'meshEnable': True, 'autoFailoverEnable': True, 'defGatewayEnable': True, 'fullSector': True},
#     'speedTest': {'enable': False, 'interval': 120
#         },
#     'alert': {'enable': False, 'delayEnable': True, 'delay': 60},
#     'remoteLog': {'enable': False, 'port': 514, 'moreClientLog': False},
#     'advancedFeature': {'enable': False},
#     'channelLimit': {'enable': False},
#     'beaconControl': {'beaconInterval2g': 100, 'dtimPeriod2g': 1, 'rtsThreshold2g': 2347, 'fragmentationThreshold2g': 2346, 'beaconInterval5g': 100, 'dtimPeriod5g': 1, 'rtsThreshold5g': 2347, 'fragmentationThreshold5g': 2346, 'beaconInterval6g': 100, 'dtimPeriod6g': 1, 'rtsThreshold6g': 2347, 'fragmentationThreshold6g': 2346},
#     'bandSteering': {'enable': False, 'connectionThreshold': 30, 'differenceThreshold': 4, 'maxFailures': 5},
#     'bandSteeringForMultiBand': {'mode': 0},
#     'airtimeFairness': {'enable2g': False, 'enable5g': False, 'enable6g': False},
#     'led': {'enable': True},
#     'deviceAccount': {'username': 'briank', 'password': 'xxxxxxxxxxxxxxxx'},
#     'roaming': {'fastRoamingEnable': False, 'aiRoamingEnable': False, 'dualBand11kReportEnable': False, 'forceDisassociationEnable': False
#     }
# }
"""

"""
{
    'site': {
        'key': '6352bf36ba8c220ebd101513',
        'omadacId': 'ad34197ceafee03ceb999a9668ed7683',
        'primary': True,
        'name': 'Default',
        'region': 'United States',
        'timeZone': 'America/New_York',
        'scenario': 'Homelab',
        'dst': {
            'enable': False,
            'start': {}, 'end': {},
            'status': False,
            'startTime': 0,
            'endTime': 0,
            'nextStart': 0,
            'nextEnd': 0,
            'lastStart': 0,
            'lastEnd': 0
            }
        },
    'autoUpgrade': {
        'enable': False
        },
    'mesh': {
        'meshEnable': True,
        'autoFailoverEnable': True,
        'defGatewayEnable': True,
        'fullSector': True
        },
    'speedTest': {
        'enable': False,
        'interval': 120
        },
    'alert': {
        'enable': False,
        'delayEnable': True,
        'delay': 60
        },
    'remoteLog': {
        'enable': False,
        'port': 514,
        'moreClientLog': False
        },
    'advancedFeature': {
        'enable': False
        },
    'channelLimit': {
        'enable': False
        },
    'beaconControl': {
        'beaconInterval2g': 100,
        'dtimPeriod2g': 1,
        'rtsThreshold2g': 2347,
        'fragmentationThreshold2g': 2346,
        'beaconInterval5g': 100,
        'dtimPeriod5g': 1,
        'rtsThreshold5g': 2347,
        'fragmentationThreshold5g': 2346,
        'beaconInterval6g': 100,
        'dtimPeriod6g': 1,
        'rtsThreshold6g': 2347,
        'fragmentationThreshold6g': 2346
        },
    'bandSteering': {
        'enable': False,
        'connectionThreshold': 30,
        'differenceThreshold': 4,
        'maxFailures': 5
        },
    'bandSteeringForMultiBand': {
        'mode': 0
        },
    'airtimeFairness': {
        'enable2g': False,
        'enable5g': False,
        'enable6g': False
        },
    'led': {	for client in omada.getSiteClients():
		print_client(client)

        'forceDisassociationEnable': False
        }
    }
"""


class Login():
    """ this logs into the omada controller and fetches the data.
    """

    @staticmethod
    def from_json(document):
        data = json.loads(document)
        instance = Login(data['value'])
        return instance

    def __init__(self, omada):
        self.omada = omada
        logger.debug(f'Login init {self.omada}')
        # Login using the controller info in the config file.
        omada.login()
        l_settings = omada.getSiteSettings()
        l_set = siteSettingsData(l_settings)
        logger.debug("Login:    %s\n" % (l_set))

    def __eq__(self, p_other):
        return isinstance(self, Login) and self.omada == p_other.value

    def __repr__(self):
        return '%s(%r)' % (self.__class__.__name__, self.omada)

    def to_json(self):
        l_data = {
            'value': self.omada
        }
        return json.dumps(l_data)


    def loginInfo(self):
        """
        """
        #omada = Omada(config='config/omada.cfg')


        l_login = self.omada.login()
        logger.info("Logged into omada controller.")
        logger.debug('Login:       %s ' % (l_login))

class Logout():
    """ This logs out after fetching all the data.
    This helps by cleaning up the open handles etc.
    """

    def __init__(self, omada):
        self.omada = omada
        logger.debug('Logout:      %s ' % (self.omada))
        # Login using the controller info in the config file.
        omada.logout()

class FetchData():
    """ This gathers all the data from the Omada SDN controller.
    """

    def __init__(self, omada):
        self.omada = omada
        logger.debug('fetch Data   %s ' % (self.omada))

### END DBK
