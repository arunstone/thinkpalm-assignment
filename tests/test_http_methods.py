import requests
import json
import time
import allure
from rerun import rerun_on_failure
from mock_data import generate_user_data, generate_product_data, generate_login_data
from confluent_kafka import Producer
from metrics import http_requests_total, kafka_events_total, http_request_latency

# -----------------------
# Base URL and Kafka
# -----------------------
BASE_URL = "http://httpbin:80"   # Container name on Docker network
KAFKA_BOOTSTRAP = "kafka:9092"  # Kafka service from docker-compose
producer = Producer({"bootstrap.servers": KAFKA_BOOTSTRAP})


# -----------------------
# Kafka + Metrics Helper
# -----------------------
def send_event(topic, data, method=None, endpoint=None, latency=None):
    """Send event to Kafka and update Prometheus metrics."""
    producer.produce(
        topic=topic,
        key=str(time.time()).encode("utf-8"),
        value=json.dumps(data)
    )
    producer.flush()
    print(f"[Kafka] Sent event to {topic}: {data}")

    if method and endpoint:
        http_requests_total.labels(method=method, endpoint=endpoint).inc()
    if latency is not None:
        http_request_latency.labels(method=method, endpoint=endpoint).observe(latency)
    kafka_events_total.labels(topic=topic).inc()


# -----------------------
# HTTP Request Helper
# -----------------------
def send_request(method, endpoint, json_data=None):
    start = time.time()
    r = requests.request(method, f"{BASE_URL}{endpoint}", json=json_data)
    latency = time.time() - start
    return r, latency


# -----------------------
# User Events Tests
# -----------------------
@allure.feature("User Events")
class TestUserEvents:

    @allure.story("Get User Info")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_get_user_info(self):
        r, latency = send_request("GET", "/get")
        assert r.status_code == 200
        assert r.json()["url"] == f"{BASE_URL}/get"
        send_event("user_event", {"method": "GET", "url": "/get"},
                   method="GET", endpoint="/get", latency=latency)

    @allure.story("Create User")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_create_user(self):
        data = generate_user_data()
        r, latency = send_request("POST", "/post", data)
        assert r.status_code == 200
        assert r.json()["json"] == data
        send_event("user_event", {"method": "POST", "data": data},
                   method="POST", endpoint="/post", latency=latency)

    @allure.story("Patch User")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_patch_user(self):
        data = generate_user_data()
        r, latency = send_request("PATCH", "/patch", data)
        assert r.status_code == 200
        assert r.json()["json"] == data
        send_event("user_event", {"method": "PATCH", "data": data},
                   method="PATCH", endpoint="/patch", latency=latency)

    @allure.story("Delete User")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_delete_user(self):
        r, latency = send_request("DELETE", "/delete")
        assert r.status_code == 200
        assert r.json()["url"] == f"{BASE_URL}/delete"
        send_event("user_event", {"method": "DELETE", "url": "/delete"},
                   method="DELETE", endpoint="/delete", latency=latency)


# -----------------------
# Product Events Tests
# -----------------------
@allure.feature("Product Events")
class TestProductEvents:

    @allure.story("Create Product")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_create_product(self):
        data = generate_product_data()
        r, latency = send_request("PUT", "/put", data)
        assert r.status_code == 200
        assert r.json()["json"] == data
        send_event("product_event", {"method": "PUT", "data": data},
                   method="PUT", endpoint="/put", latency=latency)


# -----------------------
# Auth Events Tests
# -----------------------
@allure.feature("Auth Events")
class TestAuthEvents:

    @allure.story("Login")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_login(self):
        data = generate_login_data()
        r, latency = send_request("POST", "/post", data)
        assert r.status_code == 200
        assert r.json()["json"] == data
        send_event("auth_event", {"method": "POST", "data": data},
                   method="POST", endpoint="/post", latency=latency)

    @allure.story("Options Request")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_options_request(self):
        r, latency = send_request("OPTIONS", "/get")
        assert r.status_code == 200
        assert r.headers.get("Allow") is not None  # safer than "allow" in r.headers
        send_event("auth_event", {"method": "OPTIONS", "url": "/get"},
                   method="OPTIONS", endpoint="/get", latency=latency)

    @allure.story("Head Request")
    @rerun_on_failure(max_retries=2, delay=1)
    def test_head_request(self):
        r, latency = send_request("HEAD", "/get")
        assert r.status_code == 200
        send_event("auth_event", {"method": "HEAD", "url": "/get"},
                   method="HEAD", endpoint="/get", latency=latency)
