import pytest
from utils.api_client import APIClient

@pytest.fixture(scope = "session")
def api_client():
    return APIClient(
        base_url = "https://fakestoreapi.com"
        #headers = {"Authorization": "Bearer token_here"}
    )