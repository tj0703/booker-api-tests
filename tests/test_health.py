import requests


# Define the API endpoint URL
BASE_URL = 'https://restful-booker.herokuapp.com'

def test_health_check_returns_created():
    response = requests.get(f"{BASE_URL}/ping", timeout=5)
    assert response.status_code == 201

