from src.core.http import HttpClient


class ExampleApi:
    def __init__(self, client: HttpClient):
        self.client = client

    def get_smoke(self):
        return self.client.get("/get")
