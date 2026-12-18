from fpioa_manager import fm
from Maix import GPIO
import time

fm.register(18, fm.fpioa.GPIOHS0, force=True)
led = GPIO(GPIO.GPIOHS0, GPIO.OUT)
while True:
    led.value(1); time.sleep_ms(100)
    led.value(0); time.sleep_ms(100)
