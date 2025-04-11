# Name:  collectSiteDevicesInfo.py
# Updated: 2023-02-14

# Gather and save all the sites defined.

import logging
logger = logging.getLogger(__name__)


deviceCount: int = 0

class Device():

    def deviceRecord():
        pass

    def siteDevicesInfo(self, omada):
        """_summary_
        """
        for l_device in omada.getSiteDevices():
            logger.debug(f"Device:     {l_device}")

### END DBK
