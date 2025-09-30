from confluent_kafka import Producer
import json
from mock_data import generate_user_data, generate_product_data, generate_login_data
import time

# Kafka config
producer_config = {
    "bootstrap.servers": "localhost:9092"  # your Kafka broker
}

producer = Producer(producer_config)

# Topics
TOPICS = {
    "user_event": generate_user_data,
    "product_event": generate_product_data,
    "auth_event": generate_login_data
}

def delivery_report(err, msg):
    """Called once for each message produced to indicate delivery result."""
    if err:
        print(f"Delivery failed for record {msg.key()}: {err}")
    else:
        print(f"Record successfully produced to {msg.topic()} [{msg.partition()}] at offset {msg.offset()}")

def send_events():
    for topic, data_func in TOPICS.items():
        event_data = data_func()  # generate dynamic data
        producer.produce(
            topic=topic,
            key=str(time.time()).encode("utf-8"),  # simple unique key
            value=json.dumps(event_data),
            callback=delivery_report
        )
        producer.flush()
        print(f"Sent event to {topic}: {event_data}")

if __name__ == "__main__":
    send_events()
