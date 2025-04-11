"""
Created on Dec 14, 2020

@author: briank

https://github.com/aparrish/material-of-language/blob/master/manipulating-font-data.ipynb
https://www.freetype.org/freetype2/Docs/glyphs/index.html


    ptouch-print - Print labels with images or text on a Brother P-Touch

    Copyright (C) 2015-2019 Dominic Radermacher <blip@mockmoon-cybernetics.ch>

    This program is free software; you can redistribute it and/or modify it
    under the terms of the GNU General Public License version 3 as
    published by the Free Software Foundation

    This program is distributed in the hope that it will be useful, but
    WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
    See the GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program; if not, write to the Free Software Foundation,
    Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA

#include <gd.h>
#include "config.h"
#include "gettext.h"    /* gettext(), ngettext() */
#include "ptouch.h"

gdImage *image_load(const char *file);
void rasterline_setpixel(uint8_t* rasterline, size_t size, int pixel);
int get_baselineoffset(char *text, char *font, int fsz);
int find_fontsize(int want_px, char *font, char *text);
int needed_width(char *text, char *font, int fsz);
int print_img(ptouch_dev ptdev, gdImage *im);
int write_png(gdImage *im, const char *file);
gdImage *img_append(gdImage *in_1, gdImage *in_2);
gdImage *img_cutmark(int tape_width);
gdImage *render_text(char *font, char *line[], int lines, int tape_width);
void unsupported_printer(ptouch_dev ptdev);
int parse_args(int argc, char **argv);

// char *font_file="/usr/share/fonts/TTF/Ubuntu-M.ttf";
// char *font_file="Ubuntu:medium";
char *font_file="DejaVuSans";
char *save_png=NULL;
int verbose=0;
int fontsize=0;
bool debug=false;
"""

from PIL import Image, ImageDraw, ImageFont

# import freetype
from ptouch_common import PtouchDeviceData

MAX_LINES = 4


class Bitmap:
    """
    A 2D bitmap image represented as a list of byte values.
    Each byte indicates the state of a single pixel in the bitmap.
    A value of 0 indicates that the pixel is `off` and any other value indicates that it is `on`.
    """

    def __init__(self, width, height, pixels=None):
        self.width = width
        self.height = height
        self.pixels = pixels or bytearray(width * height)

    def __repr__(self):
        """Return a string representation of the bitmap's pixels."""
        rows = ''
        for l_y in range(self.height):
            for l_x in range(self.width):
                rows += '#' if self.pixels[l_y * self.width + l_x] else '.'
            rows += '\n'
        return rows

    def bitblt(self, src, x, y):
        """Copy all pixels from `src` into this bitmap"""
        srcpixel = 0
        dstpixel = y * self.width + x
        row_offset = self.width - src.width
        for sy in range(src.height):
            for sx in range(src.width):
                # Perform an OR operation on the destination pixel and the source pixel because glyph bitmaps may overlap if character kerning is applied, e.g.
                # in the string "AVA", the "A" and "V" glyphs must be rendered with overlapping bounding boxes.
                self.pixels[dstpixel] = self.pixels[dstpixel] or src.pixels[srcpixel]
                srcpixel += 1
                dstpixel += 1
            dstpixel += row_offset


class Glyph:

    def __init__(self, pixels, width, height, top, advance_width):
        self.bitmap = Bitmap(width, height, pixels)
        # The glyph bitmap's top-side bearing, i.e. the vertical distance from the baseline to the bitmap's top-most scanline.
        self.top = top
        # Ascent and descent determine how many pixels the glyph extends above or below the baseline.
        self.descent = max(0, self.height - self.top)
        self.ascent = max(0, max(self.top, self.height) - self.descent)
        # The advance width determines where to place the next character horizontally, that is, how many pixels we move to the right to draw the next glyph.
        self.advance_width = advance_width

    @property
    def width(self):
        return self.bitmap.width

    @property
    def height(self):
        return self.bitmap.height

    @staticmethod
    def from_glyphslot(slot):
        """
        Construct and return a Glyph object from a FreeType GlyphSlot.
        """
        pixels = Glyph.unpack_mono_bitmap(slot.bitmap)
        width, height = slot.bitmap.width, slot.bitmap.rows
        top = slot.bitmap_top
        # The advance width is given in FreeType's 26.6 fixed point format, which means that the pixel values are multiples of 64.
        advance_width = slot.advance.x / 64
        return Glyph(pixels, width, height, top, advance_width)

    @staticmethod
    def unpack_mono_bitmap(bitmap):
        """
        Unpack a freetype FT_LOAD_TARGET_MONO glyph bitmap into a bytearray where each
        pixel is represented by a single byte.
        """
        # Allocate a bytearray of sufficient size to hold the glyph bitmap.
        data = bytearray(bitmap.rows * bitmap.width)
        # Iterate over every byte in the glyph bitmap.
        # Note that we're not iterating over every pixel in the resulting unpacked bitmap -- we're iterating over the packed bytes in the input bitmap.
        for y in range(bitmap.rows):
            for byte_index in range(bitmap.pitch):
                # Read the byte that contains the packed pixel data.
                byte_value = bitmap.buffer[y * bitmap.pitch + byte_index]
                # We've processed this many bits (=pixels) so far. This determines where we'll read the next batch of pixels from.
                num_bits_done = byte_index * 8
                # Pre-compute where to write the pixels that we're going to unpack from the current byte in the glyph bitmap.
                rowstart = y * bitmap.width + byte_index * 8
                # Iterate over every bit (=pixel) that's still a part of the output bitmap.
                # Sometimes we're only unpacking a fraction of a byte because glyphs may not always fit on a byte boundary.
                # So we make sure to stop if we unpack past the current row of pixels.
                for bit_index in range(min(8, bitmap.width - num_bits_done)):
                    # Unpack the next pixel from the current glyph byte.
                    bit = byte_value & (1 << (7 - bit_index))
                    # Write the pixel to the output bytearray.
                    # We ensure that `off`pixels have a value of 0 and `on` pixels have a value of 1.
                    data[rowstart + bit_index] = 1 if bit else 0
        return data


class Font:

    def __init__(self, filename, size):
        self.face = freetype.Face(filename)
        self.face.set_pixel_sizes(0, size)

    def glyph_for_character(self, char):
        """
        Let FreeType load the glyph for the given character and tell it to render a monochromatic bitmap representation.
        """
        self.face.load_char(char, freetype.FT_LOAD_RENDER |
                            freetype.FT_LOAD_TARGET_MONO)
        return Glyph.from_glyphslot(self.face.glyph)

    def render_character(self, char):
        glyph = self.glyph_for_character(char)
        return glyph.bitmap

    def kerning_offset(self, previous_char, char):
        """
        Return the horizontal kerning offset in pixels when rendering `char` after `previous_char`.
        Use the resulting offset to adjust the glyph's drawing position to reduces extra diagonal whitespace,
         for example in the string "AV" the bitmaps for "A" and "V" may overlap slightly with some fonts.
        In this case the glyph for "V" has a negative horizontal kerning offset as it is moved slightly towards the "A".
        """
        kerning = self.face.get_kerning(previous_char, char)
        # The kerning offset is given in FreeType's 26.6 fixed point format, which means that the pixel values are multiples of 64.
        return kerning.x / 64

    def text_dimensions(self, text):
        """
        Return (width, height, baseline) of `text` rendered in the current font.
        """
        width = 0
        max_ascent = 0
        max_descent = 0
        previous_char = None
        # For each character in the text string we get the glyph and update the overall dimensions of the resulting bitmap.
        for char in text:
            glyph = self.glyph_for_character(char)
            max_ascent = max(max_ascent, glyph.ascent)
            max_descent = max(max_descent, glyph.descent)
            kerning_x = self.kerning_offset(previous_char, char)
            # With kerning, the advance width may be less than the width of the glyph's bitmap.
            # Make sure we compute the total width so that all of the glyph's pixels fit into the returned dimensions.
            width += max(glyph.advance_width + kerning_x,
                         glyph.width + kerning_x)
            previous_char = char
        height = max_ascent + max_descent
        return (width, height, max_descent)

    def render_text(self, text, width=None, height=None, baseline=None):
        """
        Render the given `text` into a Bitmap and return it.
        If `width`, `height`, and `baseline` are not specified they are computed using the `text_dimensions' method.
        """
        if None in (width, height, baseline):
            width, height, baseline = self.text_dimensions(text)
        x = 0
        previous_char = None
        outbuffer = Bitmap(width, height)
        for char in text:
            glyph = self.glyph_for_character(char)
            # Take kerning information into account before we render the glyph to the output bitmap.
            x += self.kerning_offset(previous_char, char)
            # The vertical drawing position should place the glyph on the baseline as intended.
            y = height - glyph.ascent - baseline
            outbuffer.bitblt(glyph.bitmap, x, y)
            x += glyph.advance_width
            previous_char = char
        return outbuffer


class PrintLabel:
    """
    """

    def __init__(self, PTouchData: PtouchDeviceData):
        print(f"PrintLabel.__init__().")
        self.g_data = PTouchData

    def render_text(self, p_font, p_lines, p_line_count, p_tape_width):
        """

    gdImage *render_text(char *font, char *line[], int lines, int tape_width) {
        int brect[8];
        int i, black, x=0, tmp=0, fsz=0;
        char *p;
        gdImage *im=NULL;

        if (gdFTUseFontConfig(1) != GD_TRUE) {
            printf(_("warning: font config not available\n"));
        }
        if (fontsize > 0) {
            fsz=fontsize;
            printf(_("setting font size=%i\n"), fsz);
        } else {
            for (i=0; i<lines; i++) {
                if ((tmp=find_fontsize(tape_width/lines, font, line[i])) < 0) {
                    printf(_("could not estimate needed font size\n"));
                    return NULL;
                }
                if ((fsz == 0) || (tmp < fsz)) {
                    fsz=tmp;
                }
            }
            printf(_("choosing font size=%i\n"), fsz);
        }
        for(i=0; i<lines; i++) {
            tmp=needed_width(line[i], font_file, fsz);
            if (tmp > x) {
                x=tmp;
            }
        }
        im=gdImageCreatePalette(x, tape_width);
        gdImageColorAllocate(im, 255, 255, 255);
        black=gdImageColorAllocate(im, 0, 0, 0);
        /* gdImageStringFT(im,brect,fg,fontlist,size,angle,x,y,string) */
        /* find max needed line height for ALL lines */
        int max_height=0;
        for (i=0; i<lines; i++) {
            if ((p=gdImageStringFT(NULL, &brect[0], -black, font, fsz, 0.0, 0, 0, line[i])) != NULL) {
                printf(_("error in gdImageStringFT: %s\n"), p);
            }
            //int ofs=get_baselineoffset(line[i], font_file, fsz);
            int lineheight=brect[1]-brect[5];
            if (lineheight > max_height) {
                max_height=lineheight;
            }
        }
        /* now render lines */
        for (i=0; i<lines; i++) {
            int ofs=get_baselineoffset(line[i], font_file, fsz);
            int pos=((i)*(tape_width/(lines)))+(max_height)-ofs-1;
            if ((p=gdImageStringFT(im, &brect[0], -black, font, fsz, 0.0, 0, pos, line[i])) != NULL) {
                printf(_("error in gdImageStringFT: %s\n"), p);
            }
        }
        return im;
    }
        """

    pass

    def rasterline_setpixel(self, p_rasterline, p_size: int, p_pixel: int):
        """
    void rasterline_setpixel(uint8_t* rasterline, size_t size, int pixel) {
        if (pixel > (int)(size*8)) {
            return;
        }
        rasterline[(size-1)-(pixel/8)] |= (uint8_t)(1<<(pixel%8));
        return;
    }
        """
        if p_pixel > (p_size + 8):
            return
        p_rasterline[(p_size - 1) - (p_pixel / 8)] |= 1 << (p_pixel % 8)
        return

    def print_img(self, p_device, p_image):
        """
    int print_img(ptouch_dev ptdev, gdImage *im) {
        int d,i,k,offset,tape_width;
        uint8_t rasterline[(ptdev->devinfo->max_px)/8];

        if (!im) {
            printf(_("nothing to print\n"));
            return -1;
        }
        tape_width=ptouch_get_tape_width(ptdev);
        /* find out whether color 0 or color 1 is darker */
        d=(gdImageRed(im,1)+gdImageGreen(im,1)+gdImageBlue(im,1) < gdImageRed(im,0)+gdImageGreen(im,0)+gdImageBlue(im,0))?1:0;
        if (gdImageSY(im) > tape_width) {
            printf(_("image is too large (%ipx x %ipx)\n"), gdImageSX(im), gdImageSY(im));
            printf(_("maximum printing width for this tape is %ipx\n"), tape_width);
            return -1;
        }
        offset=64-(gdImageSY(im)/2);    /* always print centered  */
        if ((ptdev->devinfo->flags & FLAG_RASTER_PACKBITS) == FLAG_RASTER_PACKBITS) {
            if (debug) {
                printf("enable PackBits mode\n");
            }
                ptouch_enable_packbits(ptdev);
        }
        if (ptouch_rasterstart(ptdev) != 0) {
            printf(_("ptouch_rasterstart() failed\n"));
            return -1;
        }
        for (k=0; k<gdImageSX(im); k+=1) {
            memset(rasterline, 0, sizeof(rasterline));
            for (i=0; i<gdImageSY(im); i+=1) {
                if (gdImageGetPixel(im, k, gdImageSY(im)-1-i) == d) {
                    rasterline_setpixel(rasterline, sizeof(rasterline), offset+i);
                }
            }
            if (ptouch_sendraster(ptdev, rasterline, 16) != 0) {
                printf(_("ptouch_sendraster() failed\n"));
                return -1;
            }
        }
        return 0;
    }
    """
        pass

    def image_load(self, p_file):
        """

    /* --------------------------------------------------------------------
        Function    image_load()
        Description    detect the type of a image and try to load it
        Last update    2005-10-16
        Status        Working, should add debug info
       -------------------------------------------------------------------- */
    gdImage *image_load(const char *file) {
        const uint8_t png[8]={0x89,'P','N','G',0x0d,0x0a,0x1a,0x0a};
        char d[10];
        FILE *f;
        gdImage *img=NULL;

        if ((f = fopen(file, "rb")) == NULL) {    /* error cant open file */
            return NULL;
        }
        if (fread(d, sizeof(d), 1, f) != 1) {
            return NULL;
        }
        rewind(f);
        if (memcmp(d, png, 8) == 0) {
            img=gdImageCreateFromPng(f);
        }
        fclose(f);
        return img;
    }
        """
        pass

    def write_png(self, p_image, _temp_files):
        """

    int write_png(gdImage *im, const char *file) {
        FILE *f;

        if ((f = fopen(file, "wb")) == NULL) {
            printf(_("writing image '%s' failed\n"), file);
            return -1;
        }
        gdImagePng(im, f);
        fclose(f);
        return 0;
    }
        """
        pass

    def get_baseline_offset(self, p_text, p_font, pfsz):
        """

    /* --------------------------------------------------------------------
        Find out the difference in pixels between a "normal" char and one
        that goes below the font baseline
       -------------------------------------------------------------------- */
    int get_baselineoffset(char *text, char *font, int fsz) {
        int brect[8];

        if (strpbrk(text, "QgjpqyQµ") == NULL) {    /* if we have none of these */
            return 0;        /* we don't need an baseline offset */
        }                /* else we need to calculate it */
        gdImageStringFT(NULL, &brect[0], -1, font, fsz, 0.0, 0, 0, "o");
        int tmp=brect[1]-brect[5];
        gdImageStringFT(NULL, &brect[0], -1, font, fsz, 0.0, 0, 0, "g");
        return (brect[1]-brect[5])-tmp;
    }
        """
        pass

    def find_fontsize(self, p_want_px, p_font, p_text):
        """
        Find out which fontsize we need for a given font to get a
        specified pixel size
        NOTE: This does NOT work for some UTF-8 chars like µ

    int find_fontsize(int want_px, char *font, char *text) {
        int brect[8];

        for (int i=4; ; i++) {
            if (gdImageStringFT(NULL, &brect[0], -1, font, i, 0.0, 0, 0, text) != NULL) {
                break;
            }
            if (brect[1]-brect[5] <= want_px) {
                save=i;
            } else {
                break;
            }
        }
    }
        """
        l_save = 0
        if l_save == 0:
            return -1
        return l_save

    def needed_width(self, p_text, p_font, p_fsz):
        """

    int needed_width(char *text, char *font, int fsz) {
        int brect[8];

        if (gdImageStringFT(NULL, &brect[0], -1, font, fsz, 0.0, 0, 0, text) != NULL) {
            return -1;
        }
        return brect[2]-brect[0];
    }
        """
        pass

    def img_cutmark(self, p_tapewidth):
        """
    gdImage *img_cutmark(int tape_width) {
        gdImage *out=NULL;
        int style_dashed[6];

        out=gdImageCreatePalette(9, tape_width);
        if (out == NULL) {
            return NULL;
        }
        gdImageColorAllocate(out, 255, 255, 255);
        int black=gdImageColorAllocate(out, 0, 0, 0);
        style_dashed[0]=gdTransparent;
        style_dashed[1]=gdTransparent;
        style_dashed[2]=gdTransparent;
        style_dashed[3]=black;
        style_dashed[4]=black;
        style_dashed[5]=black;
        gdImageSetStyle(out, style_dashed, 6);
        gdImageLine(out, 5, 0, 5, tape_width-1, gdStyled);
        return out;
    }
        """
        pass

    def img_padding(self, p_tape_width, p_length):
        """
    gdImage *img_padding(int tape_width, int length) {
        gdImage *out=NULL;

        if ((length < 1) || (length > 256)) {
            length=1;
        }
        out=gdImageCreatePalette(length, tape_width);
        if (out == NULL) {
            return NULL;
        }
        gdImageColorAllocate(out, 255, 255, 255);
        return out;
    }
        """
        pass

    def img_append(self, p_image_1, p_image_2):
        """
    gdImage *img_append(gdImage *in_1, gdImage *in_2) {
        gdImage *out=NULL;
        int width=0;
        int i_1_x=0;
        int length=0;

        if (in_1 != NULL) {
            width=gdImageSY(in_1);
            length=gdImageSX(in_1);
            i_1_x=gdImageSX(in_1);
        }
        if (in_2 != NULL) {
            length += gdImageSX(in_2);
            /* width should be the same, but let's be sure */
            if (gdImageSY(in_2) > width) {
                width=gdImageSY(in_2);
            }
        }
        if ((width == 0) || (length == 0)) {
            return NULL;
        }
        out=gdImageCreatePalette(length, width);
        if (out == NULL) {
            return NULL;
        }
        gdImageColorAllocate(out, 255, 255, 255);
        gdImageColorAllocate(out, 0, 0, 0);
        if (debug) {
            printf("debug: created new img with size %d * %d\n", length, width);
        }
        if (in_1 != NULL) {
            gdImageCopy(out, in_1, 0, 0, 0, 0, gdImageSX(in_1), gdImageSY(in_1));
            if (debug) {
                printf("debug: copied part 1\n");
            }
        }
        if (in_2 != NULL) {
            gdImageCopy(out, in_2, i_1_x, 0, 0, 0, gdImageSX(in_2), gdImageSY(in_2));
            if (debug) {
                printf("copied part 2\n");
            }
        }
        return out;
    }
        """
        pass

# ## END DBK
