# SPDX-FileCopyrightText: 2021 ladyada for Adafruit Industries
# SPDX-License-Identifier: MIT

"""
This example will test out the display on the 1.8" TFT Shield
"""

import sys
import time

import board
import displayio
import supervisor
from adafruit_seesaw.tftshield18 import TFTShield18
from fourwire import FourWire

from adafruit_st7735r import ST7735R

# Release any display and its resources kept from an earlier run.
if sys.implementation.version[0] < 11:
    displayio.release_displays()
elif supervisor.runtime.display:
    supervisor.runtime.display.deinit()

ss = TFTShield18()

spi = board.SPI()
tft_cs = board.D10
tft_dc = board.D8

display_bus = FourWire(spi, command=tft_dc, chip_select=tft_cs)

ss.tft_reset()
display = ST7735R(display_bus, width=160, height=128, rotation=90, bgr=True)
# Show the REPL and errors on this display.
if sys.implementation.version[0] >= 11:
    supervisor.runtime.display = display

ss.set_backlight(True)

while True:
    buttons = ss.buttons

    if buttons.right:
        print("Button RIGHT!")

    if buttons.down:
        print("Button DOWN!")

    if buttons.left:
        print("Button LEFT!")

    if buttons.up:
        print("Button UP!")

    if buttons.select:
        print("Button SELECT!")

    if buttons.a:
        print("Button A!")

    if buttons.b:
        print("Button B!")

    if buttons.c:
        print("Button C!")

    time.sleep(0.001)
