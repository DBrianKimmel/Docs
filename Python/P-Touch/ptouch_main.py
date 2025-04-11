#!/usr/bin/python3
# encoding: utf-8
"""
ptouch is a python program to print on a Brothers PT-2430 PC Printer.

@author:     D. Brian Kimmel

@copyright:  2020-2021 by D. Brian Kimmel. All rights reserved.

@license:    MIT
"""

__all__ = []
__version__ = "1.0.0"
__date__ = '2020-12-10'
__updated__ = '2021-04-21'

import sys
import asyncio
from ptouch_usb import \
    UsbHandler
from ptouch_gui import \
    GuiApplication
from ptouch_printer import \
    PrinterHandler
from ptouch_common import \
    STATE_NEW, STATE_GUI_PRINT
from ptouch_config import \
    ConfigHandler


class MainData:
    """ Main Data = everything we know about the label and printer.
    """

    def __init__(self):
        # all the brother printers that are attached to this computer.
        self.usb_device_count: int = 0
        self.state: int = STATE_NEW
        self.device = None  # the label printing device secected if more than 1 printer
        self.label = None  # From the GUI

        # Pointers to the handler routines
        self._config = None
        self._usb = None
        self._gui = None
        self._printer = None

        self.config = None
        self.usb = None
        self.gui = None
        self.printer = None

    def __str__(self):
        l_title = 'MainData (_main:33)'
        l2 = "=" * (60 - len(l_title))
        return f"~~{l_title} {l2}\n" + \
            f"\tCount            : {self.usb_device_count}\n" + \
            f"\tDevice: {self.device}\n" + \
            f"\tLabel: {self.label}\n" + \
            f"\tConfig: {self.config}\n" + \
            f"\tUsb: {self.usb}\n" + \
            f"------ MainData\n"


class MainApp:
    """
    """

    def __init__(self):
        print(f"MainApp.__init__().")
        self.g_data = MainData()
        self.g_data.state = STATE_NEW

    def main_loop(self):
        if self.g_data.state > STATE_NEW:
            print(f"MainApp.main( Brother)")
            l_info = self.g_data._printer.ptouch_open()  # Open the printer
            self.g_data._printer.ptouch_getstatus(l_info)
            return l_erc

        if self.g_data.state > STATE_GUI_PRINT:
            print(f"MainApp.main( Print)")
            self.g_data._gui.gui_read()
            self.g_data._printer.ptouch_print_label()

    def main(self):  # IGNORE:C0111
        """
        """
        print(f"MainApp.main( Init )")
        self.g_data._config = ConfigHandler(self.g_data)
        self.g_data._usb = UsbHandler(self.g_data)
        self.g_data._gui = GuiApplication(self.g_data)
        self.g_data._printer = PrinterHandler(self.g_data)

        print(f"MainApp.main( setup )")
        self.g_data.config = self.g_data._config.config_read()
        self.g_data.usb = self.g_data._usb.usb_find_printer()
        print(f"{self.g_data.usb}")

        print(f"MainApp.main( GUI )")
        self.g_data._gui.gui_create()
        self.g_data._gui.gui_display()

        self.main_loop()
        return


if __name__ == "__main__":
    print(f"main")
    l_app = MainApp()
    l_erc = l_app.main()
    print(f"Exit Erc-{l_erc}")
    sys.exit(l_erc)

# ## END DBK
