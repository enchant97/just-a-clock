# Hardware

## Parts List

> Not affiliated with products/shops mentioned below, just included for reference

- Pico W
    - [ThePiHut](https://thepihut.com/products/raspberry-pi-pico-w)
- Adafruit 1.2" 4-Digit 7-Segment Display w/I2C Backpack
    - [ThePiHut](https://thepihut.com/products/adafruit-1-2-4-digit-7-segment-display-w-i2c-backpack-red)
- Photo Transistor Light Sensor
    - [ThePiHut](https://thepihut.com/products/photo-transistor-light-sensor)
- 1K Resistor
    - [ThePiHut](https://thepihut.com/products/resistor-packs?variant=37986550710467)

## Wiring
This section shows how to wire the components up, assuming using the default pin configurations in the firmware.

```
Display - Pico W
IO      - 3V3(OUT)
+       - VBUS
-       - GND
D       - GP4 (I2C0 SDA)
C       - GP5 (I2C0 SCL)

Light Sensor - Pico W
+            - 3V3(OUT)
-            - GP26 (ADC0)
             - 1K Resistor - GND
```
