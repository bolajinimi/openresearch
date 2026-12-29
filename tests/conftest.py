import pytest
from fastapi.testclient import TestClient

from quisentrax.main import app


@pytest.fixture()
def client():
    with TestClient(app) as client:
        yield client
