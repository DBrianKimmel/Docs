"""
Ptouch USB handler

Created on Feb 9, 2021

@author: briank

This handles the USB connected Brother P-Tpuch label printer.

pip3 install pyusb

"""

__updated__ = '2021-04-21'

import usb.core as usb_core
import usb.util as usb_util
from usb.util import \
    ENDPOINT_OUT, \
    ENDPOINT_IN, \
    ENDPOINT_TYPE_BULK, \
    ENDPOINT_TYPE_ISO
from ptouch_brother import PRINTERS, BROTHER_VENDOR
from ptouch_common import PtouchDeviceData


class UsbAllPrinters:
    """
    """

    def __init__(self):
        self.count: int = 0
        self.printers_list: list = None
        self.printer: UsbDeviceInfo = None

    def __str__(self):
        l_title = 'UsbAllPrinters(_usb:27) '
        l2 = "=" * (60 - len(l_title))
        return f"~~{l_title} {l2}\n" + \
            f"\tCount:        {self.count}\n" + \
            f"\tPrintersList: {self.printers_list}\n" + \
            f"\tPrinter:      {self.printer}\n" + \
            f"------ UsbAllPrinters\n"


class UsbDeviceInfo:
    """ This is the information that we can find after getting the USB system data.
    """

    def __init__(self):
        self.name: str = ""
        self.handle = 0
        self.vendor_id: int = 0
        self.product_id: int = 0
        self.serial: str = ''
        self.mfgr: str = ''
        self.usb_device = None
        self.usb_config = None
        self.usb_interface = None
        self.usb_bulk_out = ENDPOINT_OUT | ENDPOINT_TYPE_BULK
        self.usb_iso_in = ENDPOINT_IN | ENDPOINT_TYPE_ISO

    def __str__(self):
        l_title = 'UsbDeviceInfo (_usb:50) '
        l2 = "=" * (60 - len(l_title))
        return f"~~{l_title} {l2}\n" + \
            f"\tName:         {self.name}\n" + \
            f"\tvendorId:     {self.vendor_id:04X}\n" + \
            f"\tproductId:    {self.product_id:04X}\n" + \
            f"\tManufacturer: {self.mfgr}\n" + \
            f"\tSerial:       {self.serial}\n" + \
            f"\tInterface:    {self.usb_interface}\n" + \
            f"\tIsoIn:        {self.usb_iso_in}\n" + \
            f"------ UsbDeviceInfo\n"
#        f"\tHandle:       {self.handle}\n" + \


class UsbHandler:

    def __init__(self, p_data: PtouchDeviceData):
        print(f"  UsbHandler.__init__().")
        self.g_data: PtouchDeviceData = p_data
        self.g_data.device = UsbDeviceInfo()
        # print(f" {self.g_data.device}")

    def _extract_info(self, p_info):
        """ Extract the USB info for the printer
        """
        l_info = UsbDeviceInfo()
        l_info.vendor_id = p_info[0]
        l_info.product_id = p_info[1]
        l_info.name = p_info[2]
        return l_info

    def _fetch_mfgr(self, p_device):
        """
        """
        l_ret: str = usb_util.get_string(p_device, p_device.iManufacturer)
        return l_ret

    def _fetch_product(self, p_device):
        """
        """
        l_ret: str = usb_util.get_string(p_device, p_device.iProduct)
        return l_ret

    def _fetch_serial(self, p_device):
        """
        """
        l_ret: str = usb_util.get_string(p_device, p_device.iSerialNumber)
        return l_ret

    def usb_find_printer(self):
        """ Finda any attached printers
        If only one is found populate the usb info
        """

        def _is_printer(p_dev):
            """ There are 2 ways to identify a printer in USB land.
            Check them both.
            """
            if p_dev.bDeviceClass == 7:
                return True
            for l_cfg in p_dev:
                if usb_util.find_descriptor(l_cfg, bInterfaceClass=7) is not None:
                    return True

        print(f"  UsbHandler._find_printer().")
        l_all = UsbAllPrinters()
        l_info = UsbDeviceInfo()
        l_all.printers_list = list(usb_core.find(
            find_all=True, idVendor=BROTHER_VENDOR, custom_match=_is_printer))
        l_all.count = len(l_all.printers_list)
        if l_all.count <= 0:
            print(
                "No P-Touch printer was found. Be sure it is attached, turned on and set to 'E'.")
            exit(1)
        if l_all.count > 1:
            print(f"Too many devices are brother printers - Quitting!")
            exit(2)
        l_device = l_all.printers_list[0]
        l_info.handle = l_device
        l_info.vendor_id = l_device.idVendor
        l_info.product_id = l_device.idProduct
        l_info.name = self._fetch_product(l_device)
        l_info.mfgr = self._fetch_mfgr(l_device)
        l_info.serial = self._fetch_serial(l_device)
        # print(f"{l_device}")
        try:
            l_device.detach_kernel_driver(0)
        except:
            pass
        l_info.usb_config = _l_config = l_device.get_active_configuration()
        l_info.usb_interface = 1
        l_info.usb_bulk_out = ENDPOINT_OUT | ENDPOINT_TYPE_BULK
        l_all.printer = l_info
        self.g_data.device = l_info
        self.g_data.name = l_info.name
        # Debug
        # print(f"{l_info}")
        return l_all

    def usb_open(self, p_devices):
        """ Find the first device that we have in our table of supported devices
        """
        for l_device in p_devices:
            for l_ix in PRINTERS:
                if l_device.idProduct == l_ix[1]:
                    # At this point the printer is already opened (usblp).
                    print(f"  usb_open() - Found Printer: {l_ix}")
                    self.g_data.handle = l_device
                    # l_device.device_info.vendor_id = l_ix[0]
                    # l_device.device_info.product_id = l_ix[1]
                    self.g_data.name = l_ix[2]
                    self.g_data.max_pixel_width = l_ix[3]
                    self.g_data.dots_per_inch = l_ix[4]
                    self.g_data.flags = l_ix[5]
                    # l_device.usb_device = l_device
                    try:
                        l_device.detach_kernel_driver(0)
                    except:
                        pass
                    l_device.usb_config = _l_config = l_device.get_active_configuration()
                    l_device.usb_interface = 1
                    l_device.usb_bulk_out = ENDPOINT_OUT | ENDPOINT_TYPE_BULK
                    return l_device
                else:
                    # print(f"Skipping device {l_ix[2]}")
                    pass
        print("No P-Touch printer found on USB (remember to put switch to position E)\n")
        return None

    def usb_read(self):
        """
        """
        pass

    def usb_write(self):
        """
        """
        pass

    def usb_close(self):
        """
        """
        pass

# ## END DBK
