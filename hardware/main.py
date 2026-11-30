
from time import sleep, monotonic

from gpiozero import DistanceSensor

import motor
import led
import buzzer

from config import (
    ULTRASONIC_TRIG,
    ULTRASONIC_ECHO,
    OBSTACLE_DISTANCE
)

from api_server import start_server, get_state


sensor = DistanceSensor(
    echo=ULTRASONIC_ECHO,
    trigger=ULTRASONIC_TRIG,
    max_distance=2
)


def main():

    server = start_server()

    print("졸음운전 방지 하드웨어 시작")
    print("웹에서 시작 버튼을 눌러주세요.")

    alarm_triggered = False
    alarm_until = 0
    previous_running = False

    try:
        while True:

            current = get_state()

            running = current["running"]
            count = current["count"]

            now = monotonic()

            # 정지 상태
            if not running:
                motor.stop()
                led.all_off()
                buzzer.off()

                alarm_triggered = False
                previous_running = False

                sleep(0.05)
                continue

            # 새로 시작할 때
            if not previous_running:
                print("자동차 출발")
                alarm_triggered = False
                alarm_until = 0
                previous_running = True

            # AI 감지 5회 이상
            if count >= 5:
                motor.stop()
                led.set_led(red_on=True)
                buzzer.off()

                print("졸음 감지 5회 이상 - 정지")

                sleep(0.05)
                continue

            # AI 감지 3회 이상이면 부저 3초
            if count >= 3 and not alarm_triggered:
                buzzer.on()
                alarm_until = now + 3
                alarm_triggered = True

            if now >= alarm_until:
                buzzer.off()

            # AI 감지 횟수에 따른 LED
            if count >= 1:
                blink = int(now * 2) % 2 == 0

                led.set_led(
                    yellow_on=blink
                )
            else:
                led.set_led(
                    green_on=True
                )

            # 초음파센서 장애물 확인
            try:
                distance = sensor.distance

                if distance <= OBSTACLE_DISTANCE:
                    motor.stop()
                    led.set_led(red_on=True)

                    print(
                        f"장애물 감지: {distance * 100:.1f}cm"
                    )

                else:
                    motor.forward()

            except Exception as error:
                motor.stop()
                led.set_led(red_on=True)

                print("초음파센서 오류:", error)

            sleep(0.05)

    except KeyboardInterrupt:
        print("\n프로그램 종료")

    finally:
        motor.close()
        led.close()
        buzzer.close()
        sensor.close()

        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()

