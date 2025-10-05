FROM python:3.11-bullseye

WORKDIR /app

# -------------------------------
# Copy tests folder
# -------------------------------
COPY tests/ ./tests

WORKDIR /app/tests

# -------------------------------
# Install Python dependencies
# -------------------------------
RUN pip install --upgrade pip && \
    if [ -f requirements.txt ]; then pip install -r requirements.txt; fi && \
    pip install pytest allure-pytest requests faker

# -------------------------------
# Install Allure CLI
# -------------------------------
ENV ALLURE_VERSION=2.35.1

RUN apt-get update && \
    apt-get install -y openjdk-17-jre-headless wget unzip && \
    wget https://github.com/allure-framework/allure2/releases/download/${ALLURE_VERSION}/allure-${ALLURE_VERSION}.zip && \
    unzip allure-${ALLURE_VERSION}.zip -d /opt/ && \
    ln -s /opt/allure-${ALLURE_VERSION}/bin/allure /usr/bin/allure && \
    rm allure-${ALLURE_VERSION}.zip && \
    apt-get clean

# -------------------------------
# Mount points for host reports & screenshots
# -------------------------------
VOLUME ["/app/tests/reports", "/app/tests/screenshots"]

# -------------------------------
# Default CMD: run tests, copy JSON results and screenshots to host
# -------------------------------
CMD bash -c "\
  TMP_RESULTS=/tmp/allure-results; \
  TMP_SCREENSHOTS=/tmp/screenshots; \
  mkdir -p \$TMP_RESULTS \$TMP_SCREENSHOTS; \
  echo '🚀 Running pytest...'; \
  pytest --alluredir=\$TMP_RESULTS; \
  DATE_DIR=\$(date +%d-%B-%Y); \
  TIME_DIR=\$(date +%H.%M.%S); \
  HOST_REPORT_DIR=/app/tests/reports/\$DATE_DIR/\$TIME_DIR; \
  HOST_SCREENSHOT_DIR=/app/tests/screenshots/\$DATE_DIR/\$TIME_DIR; \
  mkdir -p \$HOST_REPORT_DIR \$HOST_SCREENSHOT_DIR; \
  echo '📂 Copying JSON results to host...'; \
  cp -r \$TMP_RESULTS/* \$HOST_REPORT_DIR/; \
  echo '📸 Copying screenshots to host...'; \
  cp -r \$TMP_SCREENSHOTS/* \$HOST_SCREENSHOT_DIR/; \
  if [ -f \$HOST_REPORT_DIR/widgets/summary.json ]; then \
    cp \$HOST_REPORT_DIR/widgets/summary.json /app/tests/reports/full.json; \
  fi; \
  echo '✅ Reports and screenshots copied to host.'"
