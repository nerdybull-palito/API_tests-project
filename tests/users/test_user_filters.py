import pytest


@pytest.mark.parametrize("status", ["active", "inactive"])
def test_user_by_status(api_client, status):
    response = api_client.get("/users", params={"status": status})
    assert response.status_code == 200
