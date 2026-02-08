import os
from locust import HttpUser, task, between


class ApiUser(HttpUser):
    host = os.getenv("API_BASE_URL", "https://httpbin.org")
    wait_time = between(0.5, 2.0)

    @task(5)
    def smoke_get(self):
        with self.client.get("/get", name="GET /get", catch_response=True) as r:
            if r.status_code != 200:
                r.failure(f"status={r.status_code}")
                return
            ctype = (r.headers.get("Content-Type") or "").lower()
            if "application/json" not in ctype:
                r.failure(f"ctype={ctype}")
                return
            r.success()

    @task(1)
    def health_like(self):
        self.client.get("/status/200", name="GET /health")
