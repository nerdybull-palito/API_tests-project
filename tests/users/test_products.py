import json


def test_get_products(api_client):
    response = api_client.get("/products/")
    #print(response.json())
    # To be able to see response in schema
    data = response.json()
    print(json.dumps(data, indent=4))
    assert response.status_code == 200


#def test_post_product(api_client):
#    product = {"title": "New Product", "price": 29.99}
#    response = api_client.post("/products/", json=product)
#    print(response.json)
#    assert response.status_code == 201


#def test_update_product(api_client):
#    product = {"title": "Update Product", "price": 39.99}
#    response = api_client.put("/products/1", json=product)
#    #print(response.json())
#    data = response.json()
#    print(json.dumps(data, indent=4))
#    assert response.status_code == 200

#def test_delete_product(api_client):
#    response = api_client.delete("/products/1")
#    #print(response.json())
#    data = response.json()
#    print(json.dumps(data, indent=4))
#   assert response.status_code == 200