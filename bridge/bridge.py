import json
import ssl
import paho.mqtt.client as mqtt

print("🚀 Bridge starting...")

# HiveMQ
HIVEMQ_BROKER = "broker.hivemq.com"
HIVEMQ_TOPIC = "farm/sensor/data"

# AWS IoT
AWS_ENDPOINT = "ada4h0n6gev2x-ats.iot.ap-south-1.amazonaws.com"
AWS_PORT = 8883
AWS_TOPIC = "smartfarm/data"

CERT = r"C:\Users\vishw\Downloads\Persevex Projects\Capstone – Complete Smart Agriculture Monitoring System (Simulation)\certificate.pem.crt"
KEY = r"C:\Users\vishw\Downloads\Persevex Projects\Capstone – Complete Smart Agriculture Monitoring System (Simulation)\private.pem.key"
ROOT_CA = r"C:\Users\vishw\Downloads\Persevex Projects\Capstone – Complete Smart Agriculture Monitoring System (Simulation)\AmazonRootCA1.pem"

# AWS client
aws_client = mqtt.Client()

print("🔐 Setting TLS...")
aws_client.tls_set(ROOT_CA, certfile=CERT, keyfile=KEY)

def on_hivemq_connect(client, userdata, flags, rc):
    print("✅ Connected to HiveMQ")
    client.subscribe(HIVEMQ_TOPIC)

def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    print("➡ Received:", payload)
    print("➡ Sending to AWS...")
    aws_client.publish(AWS_TOPIC, payload)

# HiveMQ client
client = mqtt.Client()
client.on_connect = on_hivemq_connect
client.on_message = on_message

print("🌐 Connecting to HiveMQ...")
client.connect(HIVEMQ_BROKER, 1883)

print("☁ Connecting to AWS IoT...")
aws_client.connect(AWS_ENDPOINT, AWS_PORT)

aws_client.loop_start()

print("📡 Listening for messages...")
client.loop_forever()