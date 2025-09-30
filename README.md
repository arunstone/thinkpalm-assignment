# HTTPBin Test Framework with Kafka & Allure Reporting

This project sets up a **test framework** using:
- [httpbin](https://github.com/kennethreitz/httpbin) (running in Docker)
- **Zookeeper** + **Kafka** for event streaming
- **pytest** for automated HTTP method tests
- **Allure** for rich HTML reports
- **Faker** for generating test data

---

## 🐳 Docker Setup

### Build and Start Services
Make sure Docker Desktop is running, then:

powershell
docker compose up -d --build
