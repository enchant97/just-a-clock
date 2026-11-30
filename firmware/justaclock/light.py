import time

from machine import ADC
from micropython import const

SAMPLE_REAPEATS = const(4)


class LightSensor:
    __slots__ = ("_adc",)

    def __init__(self, adc: ADC):
        self._adc = adc

    def sample(self):
        avg = 0
        for _ in range(SAMPLE_REAPEATS):
            avg += self._adc.read_u16()
            time.sleep_ms(1)
        return avg / SAMPLE_REAPEATS
