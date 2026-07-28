# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import time
from machine import Pin

led = Pin("PC10", Pin.OUT)
button = Pin("PC13", Pin.IN, Pin.PULL_UP)

while True:
    if button.value() == 0:
        led.on()
    else:
        led.off()

    # this print statement is for debugging purposed
    #print(button.value())
    time.sleep_ms(100)

