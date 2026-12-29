import requests

class BookingClient:
    def __init__(self, base_url, timeout=5):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def ping(self):
        return self.session.get(f"{self.base_url}/ping", timeout=self.timeout)

    def create_booking(self, data):
        return self.session.post(f"{self.base_url}/booking", json=data, timeout=self.timeout)
    