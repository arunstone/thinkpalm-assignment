from prometheus_client import start_http_server, Counter, Summary
import time
import threading
import pytest
import os
import argparse

# -----------------------
# Prometheus metrics
# -----------------------
http_requests_total = Counter(
    "http_requests_total", "Total HTTP requests", ["method", "endpoint"]
)
http_request_latency = Summary(
    "http_request_latency_seconds", "HTTP request latency", ["method", "endpoint"]
)
kafka_events_total = Counter(
    "kafka_events_total", "Total Kafka events sent", ["topic"]
)

# -----------------------
# Parse CLI args
# -----------------------
parser = argparse.ArgumentParser()
parser.add_argument("--alluredir", default="/app/allure-results", help="Allure results directory")
args = parser.parse_args()

# -----------------------
# Run pytest
# -----------------------
def run_tests():
    """Run pytest inside same process and generate Allure results."""
    os.makedirs(args.alluredir, exist_ok=True)
    pytest_args = [
        "-v",
        "tests/test_http_methods.py",
        f"--alluredir={args.alluredir}"
    ]
    return pytest.main(pytest_args)

# -----------------------
# Main
# -----------------------
if __name__ == "__main__":
    METRICS_PORT = int(os.environ.get("METRICS_PORT", 8000))
    start_http_server(METRICS_PORT, addr="0.0.0.0")
    print(f"[Metrics] Prometheus metrics available at 0.0.0.0:{METRICS_PORT}")

    # Run pytest in separate thread so metrics are live immediately
    test_thread = threading.Thread(target=run_tests, daemon=True)
    test_thread.start()

    print("[Test Runner] Running tests and collecting metrics...")

    # Keep container alive so Prometheus can scrape metrics
    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        print("[Metrics] Shutting down...")
