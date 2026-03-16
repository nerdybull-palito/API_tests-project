import json

def test_check_auth(api_client):
    credentials = {"username": "john_doe", "password": "pass123"}
    response = api_client.post("/auth/login", data=credentials)
    # print(response.json())
    # To be able to see response in schema
    data = response.json()
    print(json.dumps(data, indent=4))
    assert response.status_code == 200