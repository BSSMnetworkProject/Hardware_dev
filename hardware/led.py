
from gpiozero import LED
from config import RED_LED, YELLOW_LED, GREEN_LED

red = LED(RED_LED)
yellow = LED(YELLOW_LED)
green = LED(GREEN_LED)


def set_led(red_on=False, yellow_on=False, green_on=False):
    red.value = red_on
    yellow.value = yellow_on
    green.value = green_on


def all_off():
    set_led()


def close():
    all_off()
    red.close()
    yellow.close()
    green.close()

