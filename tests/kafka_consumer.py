from confluent_kafka import Consumer, KafkaError
import json

# Kafka config
consumer_config = {
    "bootstrap.servers": "localhost:9092",
    "group.id": "event_consumer_group",
    "auto.offset.reset": "earliest"
}

consumer = Consumer(consumer_config)

# Topics to subscribe
topics = ["user_event", "product_event", "auth_event"]
consumer.subscribe(topics)

print("Starting Kafka consumer...")

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            if msg.error().code() != KafkaError._PARTITION_EOF:
                print(f"Consumer error: {msg.error()}")
            continue

        event = json.loads(msg.value().decode("utf-8"))
        print(f"Received event from {msg.topic()}: {event}")

except KeyboardInterrupt:
    print("Stopping consumer...")

finally:
    consumer.close()
