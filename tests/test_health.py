from booking_client import BookingClient


# Define the API endpoint URL
BASE_URL = 'https://restful-booker.herokuapp.com'
booking_client = BookingClient(base_url=BASE_URL)

def test_health_check_returns_created():
    response = booking_client.ping()
    assert response.status_code == 201

