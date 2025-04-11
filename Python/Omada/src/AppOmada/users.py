# Name:  AppOmada  users.py
# Updated: 2023-06-01

# https://marshmallow.readthedocs.io/en/stable/quickstart.html

from typing import List

from dataclasses import dataclass, field
from dataclasses_json import dataclass_json, Undefined, CatchAll

import logging
logger = logging.getLogger('users')


@dataclass_json(undefined=Undefined.INCLUDE)
@dataclass
class userData():
    id: str = field(default='Default')
    type: int = field(default=-999)
    roleType: int = field(default=-999)
    name: str = field(default='Default')
    email: str = field(default='Email')
    omadacId: str = field(default='omadacId')
    adopt: bool = field(default=True)
    manage: bool = field(default=True)
    license: bool = field(default=True)
    siteManage: bool = field(default=True)
    alert: bool = field(default=True)
#     'privilege': {
#         'sites': [{'name': 'Default', 'key': '6352bf36ba8c220ebd101513'}],
#         'lastVisited': '6352bf36ba8c220ebd101513',
#         'all': True
#         },
    disaster: int = field(default=-999)
    needFeedback: bool = field(default=False)
    defaultSite: bool = field(default=True)
    forceModify: bool = field(default=False)
    dbnormal: bool = field(default=True)
    unknown_things: CatchAll = field(default='')

    def __str__(self):
        l_ret = '\nCurrent User:\n'
        l_ret += '\tType:  %s    %s\n' % (self.type, self.name)
        l_ret += '\tEmail: \t%s\n' % (self.email)
        l_ret += '\tUnKnown: \t%s\n' % (self.unknown_things)
        return l_ret


class FetchData():
    """ This gathers all the data from the Omada SDN controller.
    """

    def __init__(self, omada):
        self.omada = omada
        l_cur_user = omada.getCurrentUser()
        result = userData.from_dict(l_cur_user)
        logger.debug('CurrentUser   %s ' % (result))


### END DBK
