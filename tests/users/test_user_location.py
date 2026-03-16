
def test_user_location(api_client):
    data = api_client.get("/users/1").json()

    address = data["address"]
    geo = address["geolocation"]

    assert address["city"] is not None
    assert address["number"] > 0

    lat = float(geo["lat"])
    long = float(geo["long"])

    assert -90 < lat < 90
    assert -180 < long < 180