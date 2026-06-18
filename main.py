from machine import ADC, Pin
from time import sleep

# Sensor Pins
voltage_sensor = ADC(Pin(34))   # Voltage Sensor
current_sensor = ADC(Pin(35))   # ACS712 Current Sensor

voltage_sensor.atten(ADC.ATTN_11DB)
current_sensor.atten(ADC.ATTN_11DB)

# Outputs
red_led = Pin(25, Pin.OUT)
green_led = Pin(26, Pin.OUT)
buzzer = Pin(27, Pin.OUT)

THEFT_CURRENT = 2.0  # Ampere threshold

while True:

    voltage_raw = voltage_sensor.read()
    current_raw = current_sensor.read()

    # Voltage Calculation (adjust according to your divider)
    voltage = (voltage_raw / 4095.0) * 25

    # ACS712 Current Calculation
    sensor_voltage = (current_raw / 4095.0) * 3.3
    current = abs((sensor_voltage - 1.65) / 0.185)

    power = voltage * current

    print("-------------------")
    print("Voltage =", round(voltage,2), "V")
    print("Current =", round(current,2), "A")
    print("Power   =", round(power,2), "W")

    if current > THEFT_CURRENT:
        print("ENERGY THEFT DETECTED!")
        red_led.on()
        green_led.off()
        buzzer.on()

    else:
        print("SYSTEM NORMAL")
        red_led.off()
        green_led.on()
        buzzer.off()

    sleep(1)

