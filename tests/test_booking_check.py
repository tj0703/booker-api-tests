from booking_client import BookingClient

booking_client = BookingClient(base_url='https://restful-booker.herokuapp.com')


def test_create_booking_returns_booking_details():
    data = {
        "firstname": "Jim",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
                "checkin": "2018-01-01",
                "checkout": "2019-01-01"
                        },
        "additionalneeds": "Breakfast"
        }
    response = booking_client.create_booking(data)
    assert response.status_code == 200
    body = response.json()
    assert "bookingid" in body
    assert isinstance(body["bookingid"], int)
    assert body["booking"] == data