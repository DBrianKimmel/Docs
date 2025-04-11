"""
@name:      /NFS/Vcs/Git/Ptouch/ptouch-label-print/src/ptouch/brother.py
@author:    D. Brian Kimmel
@contact:   D.BrianKimmel@gmail.com
@copyright: (c) 2021-2021 by D. Brian Kimmel
@note:      Created on Feb 27, 2021
@license:   MIT License
@summary:   This module knows all the vsalid brother info.

There are a number of printers that will work.
The printer may use a number of different tapes

"""

__updated__ = '2021-04-18'

from ptouch_common import \
    FLAG_NONE, \
    FLAG_PLITE, \
    FLAG_RASTER_PACKBITS, \
    FLAG_P700_INIT

BROTHER_VENDOR = 0x04F9

"""
  Notes:
    PT-1230PC: While it is true that this printer supports max 12mm tapes, it apparently expects > 76px data - the first 32px must be blank.
    PT-1950:   180dpi, apparently 112px printhead ?, maximum tape width 18mm - unconfirmed if it works.
    PT-2420:   180dpi, 128px, maximum tape width 24mm, must send TIFF compressed pixel data.
    PT-2430PC: 180dpi, maximum 128px.
    PT-2730:   was reported to need 48px whitespace within png-images before content is actually printed - can not check this.
    PT-D450:   I'm unsure if print width really is 128px. 180dpi, apparently 112px printhead ?, maximum tape width 18mm - unconfirmed if it works
    PT-D600:   was reported to work, but with some quirks (premature cutting of tape, printing maximum of 73mm length).
    PT-E500:   was reported by Jesse Becker with the remark that it also needs some padding (white pixels).
    PT-H500:   was reported by Eike with the remark that it might need some trailing padding.
"""
PRINTERS = [
    [BROTHER_VENDOR, 0x202c, "PT-1230PC", 128, 180, FLAG_NONE],
    [BROTHER_VENDOR, 0x2030, "PT-1230PC (PLite Mode)", 128, 180, FLAG_PLITE],
    [BROTHER_VENDOR, 0x2019, "PT-1950", 128, 180, FLAG_RASTER_PACKBITS],
    [BROTHER_VENDOR, 0x2007, "PT-2420PC", 128, 180, FLAG_RASTER_PACKBITS],
    [BROTHER_VENDOR, 0x202d, "PT-2430PC", 128, 180, FLAG_NONE],
    [BROTHER_VENDOR, 0x2031, "PT-2430PC (PLite Mode)", 128, 180, FLAG_PLITE],
    [BROTHER_VENDOR, 0x2011, "PT-2450PC", 128, 180, FLAG_RASTER_PACKBITS],
    [BROTHER_VENDOR, 0x2041, "PT-2730", 128, 180, FLAG_NONE],
    [BROTHER_VENDOR, 0x200d, "PT-3600", 384, 360, FLAG_RASTER_PACKBITS],
    [BROTHER_VENDOR, 0x2073, "PT-D450", 128, 180, FLAG_RASTER_PACKBITS],
    [BROTHER_VENDOR, 0x2074, "PT-D600", 128, 180, FLAG_RASTER_PACKBITS],
    [BROTHER_VENDOR, 0x205f, "PT-E500", 128, 180, FLAG_RASTER_PACKBITS],
    [BROTHER_VENDOR, 0x205e, "PT-H500", 128, 180, FLAG_RASTER_PACKBITS],
    [BROTHER_VENDOR, 0x2061, "PT-P700", 128, 180, FLAG_RASTER_PACKBITS | FLAG_P700_INIT],
    [BROTHER_VENDOR, 0x2064, "PT-P700 (PLite Mode)", 128, 180, FLAG_PLITE]
    ]

"""
Print area width in 180 DPI pixels
1 = tape width (mm)
2 =
"""
TAPE_PRINT_AREAS = [
    [ 6, 32, 1.0],
    [ 9, 52, 1.0],
    [12, 76, 2.0],
    [18, 120, 3.0],
    [24, 128, 3.0],
    [36, 192, 4.5]
]

# ## END DBK
