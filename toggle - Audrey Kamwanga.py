#imports the pin class from machine module
from machine import Pin
#tells the Micropython to load the time module, giving me the ability to add pauses
import time

#Define the inputs and outputs and assign them to software objects
#led1 is a pin object and is set to output mode
#sw5 is also pin object and is set to input mode with a large internal pull-down resistor
#First argument is a GPIO pin number, rather than a physical pin number
#variable name is led4 because it is led4 that lights up and off on my Pico
led4 = Pin(18, Pin.OUT)
sw5 = Pin(22, Pin.IN, Pin.PULL_DOWN)

#led is set to off
led4.value(0)
led_state = 0

#the light to turn on while the button is pressed and vice versa. Changing the == to != makes the operation work in reverse.
#while True:
#Control the LED output values, based on the received button input
    #if sw5.value() == 1:
        #led1.on()
    #else:
        #led1.off()

while True: 
    if sw5.value() == 1: # if button is pressed
#if Pico detects a button being pressed, it waits 50 miliseconds before executing the following command
        time.sleep(0.05)
        if sw5.value() == 1:
            led_state = not led_state
#if the button is pressed, turn on or off led
            led4.value(led_state)
            while sw5.value() == 1:
                time.sleep(0.01)