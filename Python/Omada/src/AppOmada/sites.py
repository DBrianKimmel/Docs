# Name:  appOmada  sites.py
# Updated: 2023-06-01

# Gather and save all the sites defined.

from typing import List

from dataclasses import dataclass, field
from dataclasses_json import dataclass_json, Undefined, CatchAll

import logging
logger = logging.getLogger('sites')

@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass
class siteData():
    """ This gets all the site data from the omada controller.


    'id': '6352bf36ba8c220ebd101513',
    'alertNum': 0,
    'wan': True,
    'lan': True,
    'lanDeviceConnectedNum': 7,
    'lanDeviceDisconnectedNum': 0,
    'wlan': True,
    'wlanDeviceConnectedNum': 3,
    'wlanDeviceDisconnectedNum': 0,
    'wlanDeviceIsolatedNum': 0,
    'lanUserNum': 43,
    'wlanUserNum': 19,
    'lanGuestNum': 0,
    'wlanGuestNum': 1,
    'unplaced': False,
    'wirelessUpgrade': False,
    'wiredUpgrade': False,
    'deviceAccount': {'username': 'briank', 'password': "{{ login_password }}" }}

    #key: str = field(default='6352bf36ba8c220ebd101513')
    #omadacId: str = field(default='ad34197ceafee03ceb999a9668ed7683')
    #primary: bool = field(default=True)
    #scenario: str=field(default='Homelab')
    """
    id: str = field(default='default_id')
    name: str = field(default='Default')
    region: str=field(default='United States')
    timeZone: str=field(default='America/New_York')
    unknown_things: CatchAll = field(default='')

    def __str__(self):
        l_ret = 'Sites:\n'
        l_ret += '\tName:       %s   %s\n' % (self.name, self.id)
        l_ret += '\tRegion:     %s   %s\n' % (self.region, self.timeZone)
        l_ret += '\tRest:       %s\n' % (self.unknown_things)
        return l_ret


class FetchData():
    """ This gathers all the data from the Omada SDN controller.
    """

    def __init__(self, omada):
        self.omada = omada
        for j_site in omada.getSites():
            result = siteData.from_dict(j_site)
            logger.debug('Site Data   %s ' % (result))

"""
# 'site': {
#     'key': '6352bf36ba8c220ebd101513',
#     'omadacId': 'ad34197ceafee03ceb999a9668ed7683',
#     'primary': True,
#     'name': 'Default',
#     'region': 'United States',
#     'timeZone': 'America/New_York',
#     'scenario': 'Homelab',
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
#     }
# },
"""

### END DBK
