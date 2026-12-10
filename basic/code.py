from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on

while True:
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on


    cpx.pixels.brightness = 0.3
    if cpx.touch_A1:
        cpx.start_tone(523)
        cpx.pixels.fill((255, 191, 0))
    elif cpx.touch_A2:
        cpx.start_tone(587)
        cpx.pixels.fill((128, 255, 0))
    elif cpx.touch_A3:
        cpx.start_tone(659)
        cpx.pixels.fill((0, 255, 64))
    elif cpx.touch_A4:
        cpx.start_tone(699)
        cpx.pixels.fill((0, 255, 255))
    elif cpx.touch_A5:
        cpx.start_tone(784)
        cpx.pixels.fill((0, 64, 255))
    elif cpx.touch_A6:
        cpx.start_tone(880)
        cpx.pixels.fill((128, 0, 255))
    elif cpx.touch_A7:
        cpx.start_tone(988)
        cpx.pixels.fill((255, 0, 191))
    else:
        cpx.stop_tone()
        cpx.pixels.fill((255, 0, 0))
    time.sleep(0.005)
