
from gpiozero import Buzzer
from config import BUZZER_PIN

buzzer = Buzzer(BUZZER_PIN)


def on():
    buzzer.on()


def off():
    buzzer.off()


def close():
    off()
    buzzer.close()

