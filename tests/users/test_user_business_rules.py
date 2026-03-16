
def test_user_business_rules(api_client):
    data = api_client.get("/users/1").json()

    assert "@" in data ["email"]
    assert len(data["password"]) > 6
    assert data["username"].islower()
    assert data["name"]["firstname"] is not None
    assert data["name"]["lastname"] is not None


