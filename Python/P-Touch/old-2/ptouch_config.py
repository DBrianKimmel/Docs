"""
@name:      /NFS/Vcs/Git/Ptouch/ptouch-label-print/src/ptouch/ptouch_config.py
@author:    D. Brian Kimmel
@contact:   D.BrianKimmel@gmail.com
@copyright: (c) 2021-2021 by D. Brian Kimmel
@note:      Created on Apr 21, 2021
@license:   MIT License
@summary:   This is a module to load (and save) config file(s).
It may also store history for labels printed.

"""

__updated__ = '2021-04-21'

import yaml

from ptouch_common import PtouchDeviceData

FILE_NAME = 'ptouch-config.yaml'

class ConfigHandler:

    def __init__(self, p_data: PtouchDeviceData):
        """
        """
        print(f"  ConfigHandler.__init__().")
        self.g_data = p_data

    def config_read(self):
        """
        """
        pass

    def open(self):
        """
        """
        yaml_file = open(FILE_NAME, 'r')
        yaml_content = yaml.load(yaml_file)


    def read(self):
        """
        """
        print("Key: Value")
        for key, value in yaml_content.items():
            print(f"{key}: {value}")


    def write(self):
        """
        """
        pass
        

# ## END DBK
