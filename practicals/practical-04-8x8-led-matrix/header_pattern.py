import time
from luma.led_matrix.device import max7219
from luma.core.interface.serial import spi, noop
from luma.core.render import canvas

serial = spi(port=0, device=0, gpio=noop())
device = max7219(serial, cascaded=1, block_orientation=-90)

SMILE = [
    0b00111100,
    0b01000010,
    0b10100101,
    0b10000001,
    0b10100101,
    0b10011001,
    0b01000010,
    0b00111100,
]

HEART = [
    0b01100110,
    0b11111111,
    0b11111111,
    0b11111111,
    0b01111110,
    0b00111100,
    0b00011000,
    0b00000000,
]

try:
    while True:
        # Show SMILE
        with canvas(device) as draw:
            for y, row in enumerate(SMILE):
                for x in range(8):
                    if (row >> (7 - x)) & 1:
                        draw.point((x, y), fill="white")
        time.sleep(2)

        # Show HEART
        with canvas(device) as draw:
            for y, row in enumerate(HEART):
                for x in range(8):
                    if (row >> (7 - x)) & 1:
                        draw.point((x, y), fill="white")
        time.sleep(2)
except KeyboardInterrupt:
    print("Program Stopped")
