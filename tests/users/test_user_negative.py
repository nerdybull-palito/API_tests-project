
# Check for invalid user
def test_get_user_invalid_id(api_client):
    response = api_client.get("/users/999999")
    print(response.json())
    assert response.status_code == 404

def test_get_user_string_id(api_client):
    response = api_client.get("/users/abc")
    assert response.status_code in (400, 404)

def test_get_user_negative_id(api_client):
    response = api_client.get("/users/-1")
    assert response.status_code == 400
