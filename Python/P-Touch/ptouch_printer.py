"""
Created on Dec 10, 2020

@author: briank

libptouch - functions to help accessing a ptouch_brother ptouch

Copyright (C) 2013-2020 Dominic Radermacher <blip@mockmoon-cybernetics.ch>

This program is distributed in the hope that it will be useful, but
WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
"""

__updated__ = '2021-04-21'

import array
import time
import usb.core as usb_core
import usb.util as usb_util
from usb.util import \
    ENDPOINT_OUT, \
    ENDPOINT_IN, \
    ENDPOINT_TYPE_BULK, \
    ENDPOINT_TYPE_ISO

from ptouch_common import \
    PtouchDeviceData, \
    PTOUCH_STATUS_READ_FAILED, \
    PTOUCH_INVALID_STATUS, \
    PtouchTapeSizeInfo

from ptouch_brother import \
    PRINTERS, \
    TAPE_PRINT_AREAS, \
    FLAG_RASTER_PACKBITS, \
    FLAG_P700_INIT, BROTHER_VENDOR


class PtouchDeviceStatus:

    def __init__(self):
        self.printheadmark = 0x80
        self.size = 0x20
        self.brother_code = "B"
        self.series_code = "0"
        self.model = 0
        self.country = "0"
        self.reserved_1 = 0
        self.error = 0
        self.media_width = 0
        self.media_type = 0
        self.ncol = 0
        self.fonts = 0
        self.jpfonts = 0
        self.mode = 0
        self.density = 0
        self.media_len = 0
        self.status_type = 0
        self.phase_type = 0
        self.phase_number = 0
        self.notif_number = 0
        self.exp = 0
        self.tape_color = 0
        self.text_color = 0
        self.hw_settings = 0
        self.reserved_2 = 0


class PtouchDevice:

    def __init__(self):
        self.device_status: PtouchDeviceStatus = PtouchDeviceStatus()
        self.usb_device = None
        self.usb_config = None
        self.usb_interface = None
        self.usb_bulk_out = ENDPOINT_OUT | ENDPOINT_TYPE_BULK
        self.usb_iso_in = ENDPOINT_IN | ENDPOINT_TYPE_ISO
        self.tape_width_px: int = 0

    def __str__(self):
        l_title = 'PtouchDevice (_printer:68)'
        l2 = "=" * (60 - len(l_title))
        return f"{l_title} {l2}\n" + \
            f"\tDevice: {self.usb_device}\n"


class PtouchDeviceBucket:

    def __init__(self, _params):
        self.usb_handle = None
        self.PtouchDeviceInfo()
        self.PtouchDeviceStatus()
        self.tape_width_pixels = 0


class PtouchPrinters:

    def __init__(self):
        pass


def setup_tape_sizes():
    l_tape = PtouchTapeSizeInfo()
    for l_ix in TAPE_PRINT_AREAS:
        l_tape.tape_width_mm = l_ix[0]
        l_tape.tape_pixels = l_ix[1]
        l_tape.tape_margin_mm = l_ix[2]


STATUS_PRINT_HEAD_MARK = 0  # 0x80
STATUS_SIZE = 1  # 0x20
STATUS_BROTHER_CODE = 2  # 0x42
STATUS_SERIES_CODE = 3  # 0x30
STATUS_MODEL_CODE = 4
STATUS_COUNTRY_CODE = 5
STATUS_MAIN_UNIT_INFORMATION = 6
STATUS_RESERVED = 7
STATUS_ERROR_INFORMATION_1 = 8
STATUS_ERROR_INFORMATION_2 = 9
STATUS_MEDIA_WIDTH = 10
STATUS_MEDIA_TYPE = 11


class PrinterHandler:
    """ Specific P-Touch commands
    """

    def __init__(self, p_data: PtouchDeviceData):
        print(f"  PrinterHandler.__init__().")
        # print(f"--- {p_data}")
        self.g_data = p_data

    def ptouch_send(self, p_device: PtouchDevice, p_data, p_len):
        """
        """
        print(f"   Send:  Data: {p_data}  Len: {p_len}")
        if p_device == None or p_len > 128:
            return -1
        print(f"  {self.g_data}")
        return

        l_ret = self.g_data.device.handle.write(p_device.usb_bulk_out, p_data)
        print(f"    Written: {l_ret}")
        if l_ret == 0:
            print(f'Write Error: Nothing Written')
            return -1
        if l_ret != p_len:
            print(f'Write Error: could only send {l_ret} of {p_len} bytes.')
            return -1
        return 0

    def decode_status(self, p_device: PtouchDevice, p_status: array, p_len: int):
        """
        """
        print(f"Decode_Status - Length: {p_len}")
        print(f" Status: {p_status},")
        print(f" 1: {p_status[1]}")
        if p_len == 32:
            if p_status[0] == 0x80 and p_status[1] == 0x20:
                print(f" 1: {p_status[0]}")
                p_device.device_status.media_width = p_status[STATUS_MEDIA_WIDTH]
        else:
            self.print_rawstatus(p_status)
            return PTOUCH_INVALID_STATUS

    def ptouch_init(self, p_device: PtouchDevice):
        """
        1B 40 = ESC @ = INIT */
        """
        print("Ptouch_init.")
        l_command = b'\x1B\x40'
        return self.ptouch_send(p_device, l_command, 2)

    def ptouch_eject(self, p_device: PtouchDevice):
        """
        print and cut tape
        """
        l_command = b'\x1A'
        return self.ptouch_send(p_device, l_command, 1)

    # -> int:
    def ptouch_sendraster(self, p_device: PtouchDevice, p_data: int, p_len: int):
        """
        """
        l_erc: int = 0
        l_buffer = bytearray(64)
        if p_len > (p_device.device_info.max_pixel_width / 8):
            return -1
        l_buffer[0] = b'\x47'
        if p_device.device_info.flags & FLAG_RASTER_PACKBITS:
            # Fake compression by encoding a single uncompressed run
            l_buffer[1] = p_len + 1
            l_buffer[2] = 0
            l_buffer[3] = p_len - 1
            l_buffer[4:] = p_data
            l_erc = self.ptouch_send(p_device, l_buffer, p_len + 4)
        else:
            l_buffer[1] = p_len
            l_buffer[2] = 0
            l_buffer[3:] = p_data
            l_erc = self.ptouch_send(p_device, l_buffer, p_len + 3)
        return l_erc

    def ptouch_get_tape_width(self, p_device: PtouchDevice):
        """
        """
        return p_device.tape_width_px

    def ptouch_get_max_width(self, p_device: PtouchDevice):
        """
        """
        return p_device.device_info.max_pixel_width

    def ptouch_lf(self, p_device: PtouchDevice):
        """
        print an empty line
        """
        l_command = b'\x5A'
        return self.ptouch_send(p_device, l_command, 1)

    def ptouch_ff(self, p_device: PtouchDevice):
        """
        print and advance tape, but do not cut
        """
        l_command = b'\x0C'
        return self.ptouch_send(p_device, l_command, 1)

    def print_rawstatus(self, p_status):
        """
        """
        print(f" Status: {p_status},")

    def ptouch_rasterstart(self, p_device: PtouchDevice):
        """
        /* 1B 69 52 01 = Select graphics transfer mode = Raster
        /* 1B 69 61 01 = switch mode (0=esc/p, 1=raster mode)
        """
        l_command_1 = b'\x1b\x69\x52\x01'
        l_command_2 = b'\x1b\x69\x61\x01'
        if p_device.device_info.flags & FLAG_P700_INIT:
            return self.ptouch_send(p_device, l_command_2, 4)
        return self.ptouch_send(p_device, l_command_1, 4)

    def ptouch_enable_packbits(self, p_device: PtouchDevice):
        """
        int ptouch_enable_packbits(ptouch_dev ptdev) {
        /* 4D 00 = disable compression */
            char cmd[] = "M\x02";    /* 4D 02 = enable packbits compression mode */
            return ptouch_send(ptdev, (uint8_t *)cmd, strlen(cmd));
        }
        """
        l_command = b'\x4D\x02'
        return self.ptouch_send(p_device, l_command, 1)

    def ptouch_locate(self):
        """ Find the brother printer amoungst the USB devices.
        """

        def is_printer(dev):
            if dev.bDeviceClass == 7:
                return True
            for cfg in dev:
                if usb_util.find_descriptor(cfg, bInterfaceClass=7) is not None:
                    return True

        print(f"  PrinterHandler.ptouch_locate().")
        p_device = PtouchDevice()
        # p_device.device_info = PtouchUsbDeviceInfo()
        p_device.device_status = PtouchDeviceStatus()
        l_devices = list(usb_core.find(
            find_all=True, idVendor=BROTHER_VENDOR, custom_match=is_printer))
        # print(f"Devices: {l_devices}")
        if len(l_devices) <= 0:
            print(
                "No P-Touch printer was found. Be sure it is attached, turned on and set to 'E'.")
            return None
        for l_device in l_devices:
            for l_ix in PRINTERS:
                if l_device.idProduct == l_ix[1]:
                    # At this point the printer is already opened (usblp).
                    print(f"  Found Printer: {l_ix}")
                    p_device.device_info.vendor_id = l_ix[0]
                    p_device.device_info.product_id = l_ix[1]
                    p_device.device_info.name = l_ix[2]
                    p_device.device_info.max_pixel_width = l_ix[3]
                    p_device.device_info.dots_per_inch = l_ix[4]
                    p_device.device_info.flags = l_ix[5]
                    p_device.usb_device = l_device
                    try:
                        l_device.detach_kernel_driver(0)
                    except:
                        pass
                    p_device.usb_config = _l_config = l_device.get_active_configuration()
                    p_device.usb_interface = 1
                    p_device.usb_bulk_out = ENDPOINT_OUT | ENDPOINT_TYPE_BULK
                    return p_device
                else:
                    print(f"    Skipping device {l_ix[2]}")
        print("No P-Touch printer found on USB (remember to put switch to position E)\n")
        return None

    def ptouch_open(self) -> int:
        """ This will open the printer and get the printer status.
        """
        l_ret = 0
        print(f"  PrinterHandler.ptouch_open().")
        setup_tape_sizes()
        print(f"    Return:{l_ret}")
        return l_ret

    def ptouch_getstatus(self, p_device: PtouchDevice):
        """
        """
        print(f"    ptouch_getstatus {p_device}")
        l_count = 0
        l_zero = '\x00'.encode('utf-8')
        l_ary = array.array('B', l_zero * 32)
        l_command = b'\x1biS'  # 1B 69 53 = ESC i S = Status info request
        l_erc = self.ptouch_send(p_device, l_command, 3)

        while l_count < 10:
            l_len = self.g_data.handle.read(
                p_device.usb_iso_in, l_ary, timeout=1000)
            print(f"Count: {l_count}    Len: {l_len}")
            if l_len > 0:
                self.g_data.status_string = l_ary
                l_erc = self.decode_status(p_device, l_ary, l_len)
                return l_erc

            time.sleep(0.1)
            l_count += 1
        return PTOUCH_STATUS_READ_FAILED

    def ptouch_close(self, _p_device: PtouchDevice):
        """
        """
        return 0

# ## END DBK
