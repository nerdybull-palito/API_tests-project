import json


def test_get_carts(api_client):
    response = api_client.get("/carts/")
    #print(response.json())
    # To be able to see response in schema
    #data = response.json()
    #print(json.dumps(data, indent=4))
    assert response.status_code == 200

def test_get_cart(api_client):
    response = api_client.get("/carts/1")
    #print(response.json())
    # To be able to see response in schema
    data = response.json()
    print(json.dumps(data, indent=4))
    assert response.status_code == 200

    