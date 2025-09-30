import pytest
import threading
from metrics import start_metrics_server

@pytest.fixture(scope="session", autouse=True)
def prometheus_metrics_server():
    """
    Start Prometheus metrics server once per test session.
    Exposed on port 8000 by default (see metrics.py).
    """
    thread = threading.Thread(target=start_metrics_server, daemon=True)
    thread.start()
    yield
    # no explicit teardown needed since daemon thread dies with pytest
