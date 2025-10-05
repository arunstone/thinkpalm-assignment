import pytest
from faker import Faker
from datetime import datetime
import os

# Base folders inside container or mapped volume
# These are mapped in Dockerfiles / docker-compose volumes
BASE_REPORTS_DIR = os.path.join(os.getcwd(), "reports")
BASE_SCREENSHOTS_DIR = os.path.join(os.getcwd(), "screenshots")

@pytest.fixture(scope="session")
def faker_instance():
    """Faker instance for generating random test data."""
    return Faker()

@pytest.fixture(scope="session")
def base_url():
    """Base URL for HTTPBIN service, reads from env set in Docker compose."""
    host = os.getenv("HTTPBIN_HOST", "host.docker.internal")
    port = os.getenv("HTTPBIN_PORT", "8080")
    return f"http://{host}:{port}"

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    """
    Dynamically create per-run report and screenshot folders.
    Compatible with both dev-Dockerfile (if needed) and tests-Dockerfile (Allure/pytest execution).
    """
    now = datetime.now()
    date_str = now.strftime("%d-%B-%Y")
    time_str = now.strftime("%H.%M.%S")

    # Dynamic report folder (used by pytest-html / Allure results)
    report_dir = os.path.join(BASE_REPORTS_DIR, date_str, time_str)
    os.makedirs(report_dir, exist_ok=True)

    # Dynamic screenshot folder (used by Selenium / requests tests if needed)
    screenshot_dir = os.path.join(BASE_SCREENSHOTS_DIR, date_str, time_str)
    os.makedirs(screenshot_dir, exist_ok=True)

    # Configure pytest-html / Allure output
    config.option.htmlpath = os.path.join(report_dir, f"{time_str}-report.html")
    config.screenshot_dir = screenshot_dir

    print(f"\n📂 Reports will be saved in: {report_dir}")
    print(f"📸 Screenshots (if any) will be saved in: {screenshot_dir}")
