# from dotenv import load_dotenv
# import os

# load_dotenv()  # loads .env file

# BASE_URL = os.getenv("BASE_URL")
# KAFKA_BOOTSTRAP = os.getenv("KAFKA_BROKER")
# TOPIC_USER = os.getenv("TOPIC_USER")
# TOPIC_PRODUCT = os.getenv("TOPIC_PRODUCT")
# TOPIC_AUTH = os.getenv("TOPIC_AUTH")
# ALLURE_DIR = os.getenv("ALLURE_RESULTS_DIR", "allure-results")


import requests
import json
import time
import allure
from rerun import rerun_on_failure
from mock_data import generate_user_data, generate_product_data, generate_login_data
from confluent_kafka import Producer
from zookeeper_helper import start_zookeeper, start_kafka

BASE_URL = "http://localhost"

# -----------------------
# Kafka Setup
# -----------------------
KAFKA_BOOTSTRAP = "localhost:9092"
producer = Producer({"bootstrap.servers": KAFKA_BOOTSTRAP})

TOPICS = {
    "user_event": generate_user_data,
    "product_event": generate_product_data,
    "auth_event": generate_login_data
}


def send_event(topic, data):
    """Send an event to Kafka."""
    producer.produce(
        topic=topic,
        key=str(time.time()).encode("utf-8"),
        value=json.dumps(data)
    )
    producer.flush()
    print(f"[Kafka] Sent event to {topic}: {data}")


# -----------------------
# Start Zookeeper + Kafka (only first time)
# -----------------------
start_zookeeper()
start_kafka()
time.sleep(5)


# -----------------------
# HTTP Method Tests with Allure
# -----------------------

# -----------------------
# User Events
# -----------------------
@allure.feature("User Events")
class TestUserEvents:

    @allure.story("Get User Info")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_get_user_info(self):
        with allure.step("Sending GET request to /get"):
            r = requests.get(f"{BASE_URL}/get")
            assert r.status_code == 200
            assert r.json()["url"] == f"{BASE_URL}/get"
            send_event("user_event", {"method": "GET", "url": f"{BASE_URL}/get"})

    @allure.story("Create User")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_create_user(self):
        data = generate_user_data()
        with allure.step("Sending POST request to /post with user data"):
            r = requests.post(f"{BASE_URL}/post", json=data)
            assert r.status_code == 200
            assert r.json()["json"] == data
            send_event("user_event", {"method": "POST", "data": data})

    @allure.story("Patch User")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_patch_user(self):
        data = generate_user_data()
        with allure.step("Sending PATCH request to /patch with user data"):
            r = requests.patch(f"{BASE_URL}/patch", json=data)
            assert r.status_code == 200
            assert r.json()["json"] == data
            send_event("user_event", {"method": "PATCH", "data": data})

    @allure.story("Delete User")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_delete_user(self):
        with allure.step("Sending DELETE request to /delete"):
            r = requests.delete(f"{BASE_URL}/delete")
            assert r.status_code == 200
            assert r.json()["url"] == f"{BASE_URL}/delete"
            send_event("user_event", {"method": "DELETE", "url": f"{BASE_URL}/delete"})


# -----------------------
# Product Events
# -----------------------
@allure.feature("Product Events")
class TestProductEvents:

    @allure.story("Create Product")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_create_product(self):
        data = generate_product_data()
        with allure.step("Sending PUT request to /put with product data"):
            r = requests.put(f"{BASE_URL}/put", json=data)
            assert r.status_code == 200
            assert r.json()["json"] == data
            send_event("product_event", {"method": "PUT", "data": data})


# -----------------------
# Auth / Login Events
# -----------------------
@allure.feature("Auth Events")
class TestAuthEvents:

    @allure.story("Login")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_login(self):
        data = generate_login_data()
        with allure.step("Sending POST request to /post with login data"):
            r = requests.post(f"{BASE_URL}/post", json=data)
            assert r.status_code == 200
            assert r.json()["json"] == data
            send_event("auth_event", {"method": "POST", "data": data})

    @allure.story("Options Request")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_options_request(self):
        with allure.step("Sending OPTIONS request to /get"):
            r = requests.options(f"{BASE_URL}/get")
            assert r.status_code == 200
            assert "allow" in r.headers
            send_event("auth_event", {"method": "OPTIONS", "url": f"{BASE_URL}/get"})

    @allure.story("Head Request")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_head_request(self):
        with allure.step("Sending HEAD request to /get"):
            r = requests.head(f"{BASE_URL}/get")
            assert r.status_code == 200
            send_event("auth_event", {"method": "HEAD", "url": f"{BASE_URL}/get"})
