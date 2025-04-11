# Name:  AppOmada  appOmada.py
# Updated: 2023-06-02

import time
import asyncio

from AppOmada.omada import Omada

from AppOmada import login
from AppOmada import users
from AppOmada import sites
from AppOmada import clients
from AppOmada import devices

import logging
logger = logging.getLogger('appOmada')
logger.info('Importing appOmada now.')

async def run(p_config):
    """ This will read all the data it can from the omada controller.
    """
    logger.info(f"Running appOmada module now. {time.strftime('%X')}")

    omada = Omada(config='config/omada.cfg')
    logger.debug(f"Config: {p_config}")

    login.Login(omada)
    users.FetchData(omada)
    sites.FetchData(omada)
    clients.FetchData(omada)
    devices.FetchData(omada)
    login.Logout(omada)

    logger.info(f"appOmada is now finished at {time.strftime('%X')}")

### END DBK
