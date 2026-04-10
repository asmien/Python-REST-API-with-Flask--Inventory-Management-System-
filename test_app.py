import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client


def test_get_inventory(client):
    response = client.get('/inventory')
    assert response.status_code == 200


def test_add_item(client):
    response = client.post('/inventory', json={
        "name": "Test Item",
        "price": 100,
        "stock": 10
    })
    assert response.status_code == 201
    assert response.json["name"] == "Test Item"


def test_get_single_item(client):
    response = client.post('/inventory', json={
        "name": "Test2",
        "price": 50,
        "stock": 5
    })

    item_id = response.json["id"]
    response = client.get(f'/inventory/{item_id}')
    assert response.status_code == 200


def test_update_item(client):
    response = client.post('/inventory', json={
        "name": "Test3",
        "price": 20,
        "stock": 2
    })

    item_id = response.json["id"]

    response = client.patch(f'/inventory/{item_id}', json={
        "price": 30,
        "stock": 5
    })

    assert response.status_code == 200
    assert response.json["price"] == 30


def test_delete_item(client):
    response = client.post('/inventory', json={
        "name": "Test4",
        "price": 10,
        "stock": 1
    })

    item_id = response.json["id"]

    response = client.delete(f'/inventory/{item_id}')
    assert response.status_code == 200


def test_fetch_api(client):
    response = client.get('/fetch/737628064502')
    assert response.status_code in [200, 404]