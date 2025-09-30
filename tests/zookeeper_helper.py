import subprocess
import time

ZOOKEEPER_CONTAINER = "zookeeper"
KAFKA_CONTAINER = "kafka"

def start_zookeeper():
    """Start Zookeeper container if not running."""
    print("Starting Zookeeper container...")
    subprocess.run([
        "docker", "run", "-d",
        "--name", ZOOKEEPER_CONTAINER,
        "-p", "2181:2181",
        "zookeeper"
    ], check=False)
    time.sleep(5)  # wait a bit for Zookeeper to start
    print("Zookeeper started.")


def start_kafka():
    """Start Kafka container linked with Zookeeper."""
    print("Starting Kafka container...")
    subprocess.run([
        "docker", "run", "-d",
        "--name", KAFKA_CONTAINER,
        "-p", "9092:9092",
        "--link", ZOOKEEPER_CONTAINER,
        "wurstmeister/kafka",
        "sh", "-c",
        "export KAFKA_ADVERTISED_HOST_NAME=localhost && "
        "/opt/kafka/bin/kafka-server-start.sh /opt/kafka/config/server.properties"
    ], check=False)
    time.sleep(10)  # wait for Kafka to start
    print("Kafka started.")


def stop_zookeeper_kafka():
    """Stop and remove Kafka and Zookeeper containers."""
    print("Stopping Kafka and Zookeeper...")
    subprocess.run(["docker", "rm", "-f", KAFKA_CONTAINER], check=False)
    subprocess.run(["docker", "rm", "-f", ZOOKEEPER_CONTAINER], check=False)
    print("Stopped and removed containers.")


if __name__ == "__main__":
    start_zookeeper()
    start_kafka()
    # Use stop_zookeeper_kafka() when you want to cleanup
