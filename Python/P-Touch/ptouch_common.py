"""
Created on Feb 3, 2021

@author: briank

libptouch - functions to help accessing a ptouch_brother ptouch

Copyright (C) 2013-2020 Dominic Radermacher <blip@mockmoon-cybernetics.ch>

This program is distributed in the hope that it will be useful, but
WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
"""

__updated__ = '2021-04-21'

FLAG_NONE = 0
FLAG_UNSUP_RASTER = 1
FLAG_RASTER_PACKBITS = 2
FLAG_PLITE = 4
FLAG_P700_INIT = 8

# Status return codes
PTOUCH_OK = 0
PTOUCH_STATUS_READ_FAILED = 100
PTOUCH_INVALID_STATUS = 101
PTOUCH_ERROR = 300

STATE_NEW = 0
STATE_CONFIG_READ = 10
STATE_USB_FOUND = 20
STATE_USB_OPEN = 30
STATE_GUI_PRINT = 40
STATE_GUI_QUIT = 50


class PtouchFontInformation:
    """ All the font details needed to print a label.
    """

    def __init__(self):
        self.name: str = ''
        self.size: int = 14


class PtouchLabelText:
    """ All the text to print on the label.
    """

    def __init__(self):
        self.line1: str = ''
        self.line2: str = ''
        self.line3: str = ''
        self.line4: str = ''


class PtouchDeviceData:

    def __init__(self):
        self.name: str = 'No device found'
        self.handle: int = None
        self.status_string: str = None
        self.font: PtouchFontInformation = PtouchFontInformation()
        self.text: PtouchLabelText = PtouchLabelText()
        # self.current_font: str = "Adobe Helvetica"
        # self.current_fontsize: int = 14
        # self.line1_text: str = ""
        # self.line2_text: str = ""
        # self.line3_text: str = ""
        # self.line4_text: str = ""
        self.max_pixel_width: int = 0
        self.dots_per_inch: int = 0
        self.flags = 0
        self.tape_width_mm: int = 12
        self.exit_button: int = 0

        self.device_info: None
        self.device_status: None
        self.usb_device = None
        self.usb_config = None
        self.usb_interface = None
        self.tape_width_px: int = 0

    def __repr__(self):
        return self

    def __str__(self):
        headstr = "    " + self._str()

        l1 = f"{headstr}"
        l2 = "=" * (60 - len(l1))
        return \
            f"{l1} {l2}\n" + \
            f"\tPrinterName     : {self.name}\n" + \
            f"\tFontName        : {self.current_font}\n" + \
            f"\tFontSize        : {self.current_fontsize}\n" + \
            f"\tLine-1          : {self.line1_text}\n" + \
            f"\tLine-2          : {self.line2_text}\n" + \
            f"\tLine-3          : {self.line3_text}\n" + \
            f"\tLine-4          : {self.line4_text}\n" + \
            f"\tMaxPixelWidth   : {self.max_pixel_width}\n" + \
            f"\tExitButton      : {self.exit_button}\n"

    def _str(self):
        return "PtouchDeviceData_1"


class PtouchTapeSizeInfo:

    def __init__(self):
        """
        struct _pt_tape_info {
            uint8_t mm;        /* Tape width in mm */
            uint16_t px;        /* Printing area in px */
            double margins;        /* default tape margins in mm */
        """
        self.tape_width_mm: int = 0
        self.tape_pixels: int = 0
        self.tape_margin_mm: float = 0.0

# ## END DBK
