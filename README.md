# THINKPALM - LOG

Automated HTTP tests with **pytest**, **Kafka**, **Prometheus metrics**, **Grafana dashboards**, and **Allure reports** using Docker.

---

## **Setup**

1. Clone repo:

```bash
git clone <repo-url>
cd THINKPALM-LOG
```

2. Create Allure directories:

**Windows PowerShell:**

```powershell
New-Item -ItemType Directory -Path .\allure-results, .\allure-reports
```

**Linux/macOS:**

```bash
mkdir -p ./allure-results ./allure-reports
```

3. Build and start containers:

```bash
docker-compose down -v
docker-compose up --build
```

---

## **Access Services**

* **Allure UI:** [http://localhost:5050](http://localhost:5050)
* **Prometheus:** [http://localhost:9090](http://localhost:9090)
* **Grafana:** [http://localhost:3000](http://localhost:3000)
* **httpbin:** [http://localhost](http://localhost)

---

## **Metrics**

* `http_requests_total{method,endpoint}` → HTTP requests count
* `http_request_latency_seconds{method,endpoint}` → HTTP request latency
* `kafka_events_total{topic}` → Kafka events sent

---

## **Run Tests Manually (Optional)**

```bash
docker exec -it test-runner python /app/metrics.py --alluredir=/app/allure-results
```

Allure UI will automatically display the results.

---

## **Stop Containers**

```bash
docker-compose down
```
