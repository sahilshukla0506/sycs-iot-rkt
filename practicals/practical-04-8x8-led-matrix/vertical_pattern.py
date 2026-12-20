import time
from luma.led_matrix.device import max7219
from luma.core.interface.serial import spi, noop
from luma.core.render import canvas
from luma.core.virtual import viewport

serial = spi(port=0, device=0, gpio=noop())
device = max7219(serial, cascaded=1, block_orientation=-90)

# 8x8 SMILE pattern (binary rows)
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

# 8x8 HEART pattern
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

patterns = [SMILE, HEART]
virtual = viewport(device, width=device.width, height=len(patterns) * 8)

with canvas(virtual) as draw:
    for i, pattern in enumerate(patterns):
        for y, row in enumerate(pattern):
            for x in range(8):
                if (row >> (7 - x)) & 1:
                    draw.point((x, i * 8 + y), fill="white")

for i in range(virtual.height - device.height + 1):
    virtual.set_position((0, i))
    time.sleep(0.5)
