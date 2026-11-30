
from gpiozero import Motor, PWMOutputDevice

# 모터 핀 설정
motor1 = Motor(forward=17, backward=27)
motor2 = Motor(forward=22, backward=23)

# 모터 속도 제어
ena = PWMOutputDevice(12, initial_value=0)
enb = PWMOutputDevice(13, initial_value=0)

# 전진
def forward():
    ena.value = 0.3
    enb.value = 0.3

    motor1.forward()
    motor2.forward()

# 우회전
def right():
    ena.value = 0.3
    enb.value = 0.1

    motor1.forward()
    motor2.forward()

# 정지
def stop():
    motor1.stop()
    motor2.stop()

    ena.off()
    enb.off()

