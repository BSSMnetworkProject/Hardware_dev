
from gpiozero import Motor, PWMOutputDevice
from config import (
    MOTOR1_FORWARD, MOTOR1_BACKWARD,
    MOTOR2_FORWARD, MOTOR2_BACKWARD,
    MOTOR1_ENABLE, MOTOR2_ENABLE,
    NORMAL_SPEED
)

motor1 = Motor(
    forward=MOTOR1_FORWARD,
    backward=MOTOR1_BACKWARD
)

motor2 = Motor(
    forward=MOTOR2_FORWARD,
    backward=MOTOR2_BACKWARD
)

ena = PWMOutputDevice(MOTOR1_ENABLE, initial_value=0)
enb = PWMOutputDevice(MOTOR2_ENABLE, initial_value=0)


def drive(left_speed=NORMAL_SPEED, right_speed=NORMAL_SPEED):
    left_speed = max(0, min(1, left_speed))
    right_speed = max(0, min(1, right_speed))

    ena.value = left_speed
    enb.value = right_speed

    motor1.forward()
    motor2.forward()


def forward():
    drive()


def stop():
    motor1.stop()
    motor2.stop()

    ena.off()
    enb.off()


def close():
    stop()
    motor1.close()
    motor2.close()
    ena.close()
    enb.close()

