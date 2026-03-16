from jsonschema import validate
from utils.schemas.user_schema import user_schema

def test_get_users(api_client):
    response = api_client.get("/users/")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

    # This checks that there is data in json response
    assert data[0]["id"] is not None

    # check if Content-Type starts with "application/json"
    assert response.headers["Content-Type"].startswith("application/json")

    # To check performance
    assert response.elapsed.total_seconds() < 2

    validate(instance=data[0], schema=user_schema)


def test_user_schema(api_client):
    response = api_client.get("/users/1")
    assert response.status_code == 200

    validate(instance=response.json(), schema=user_schema)
