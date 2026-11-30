
from gpiozero import Buzzer
from time import sleep

# 부저 설정
buzzer = Buzzer(26)

print("부저 테스트 시작")

try:
    buzzer.on()
    sleep(1)
    buzzer.off()

    print("부저 테스트 완료")

finally:
    buzzer.off()
    buzzer.close()

