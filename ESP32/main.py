import network
import time
import ujson
from umqtt.simple import MQTTClient
from machine import Pin, ADC
import dht

SSID = "Wokwi-GUEST"
PASSWORD = ""

MQTT_BROKER = "broker.hivemq.com"
MQTT_TOPIC = "farm/sensor/data"

dht_sensor = dht.DHT22(Pin(15))
soil = ADC(Pin(34))
soil.atten(ADC.ATTN_11DB)

led = Pin(2, Pin.OUT)

# WiFi connect
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(SSID, PASSWORD)

while not wifi.isconnected():
    time.sleep(1)

print("WiFi connected")

# MQTT connect
client = MQTTClient("wokwi-client", MQTT_BROKER)
client.connect()

print("MQTT connected")

while True:
    dht_sensor.measure()

    temp = dht_sensor.temperature()
    humidity = dht_sensor.humidity()

    soil_value = soil.read()
    soil_percent = int((soil_value / 4095) * 100)

    data = {
        "temperature": temp,
        "humidity": humidity,
        "soil_moisture": soil_percent
    }

    msg = ujson.dumps(data)
    print(msg)

    client.publish(MQTT_TOPIC, msg)

    if soil_percent < 30:
        led.on()
    else:
        led.off()

    time.sleep(10)