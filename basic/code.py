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
    if cpx.touch_A1:
        cpx.start_tone(523)
    elif cpx.touch_A2:
        cpx.start_tone(587)
    elif cpx.touch_A3:
        cpx.start_tone(659)
    elif cpx.touch_A4:
        cpx.start_tone(699)
    elif cpx.touch_A5:
        cpx.start_tone(784)
    elif cpx.touch_A6:
        cpx.start_tone(880)
    elif cpx.touch_A7:
        cpx.start_tone(988)
    else:
        cpx.stop_tone()
