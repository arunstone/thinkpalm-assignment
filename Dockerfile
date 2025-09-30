FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y git curl && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt /app/requirements.txt
RUN pip install -r /app/requirements.txt
# Extra packages
RUN pip install httpbin gunicorn

# Copy project files
COPY tests/ ./tests/
COPY metrics.py ./metrics.py
COPY conftest.py ./conftest.py

# Ensure Allure results directory exists
RUN mkdir -p /app/allure-results

EXPOSE 80 8000

# Run metrics + pytest automatically when container starts
CMD ["sh", "-c", "python /app/metrics.py --alluredir=/app/allure-results"]
