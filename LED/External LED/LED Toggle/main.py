################################################
## External LED Toggle                        ##
## Language: Python                           ##
## Author: Jacob Waters                       ##
## Github: github.com/jpwaters09              ##
## Copyright (c) 2027 Jacob Waters            ##
## Contact me: jacob@jpwaters09.com           ##
################################################

from machine import Pin

led = Pin(0, Pin.OUT)

led.toggle()
