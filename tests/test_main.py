
import pytest

import app.main as main
from app.product import Product


@pytest.fixture
def client():
    main.app.config["TESTING"] = True

    with main.app.test_client() as client:
        yield client


def test_home(client, monkeypatch):
    products = [Product(1, "Laptop", 15000, 10)]

    monkeypatch.setattr(
        main.inventory,
        "get_all_products",
        lambda: products
    )

    response = client.get("/")

    assert response.status_code == 200
    assert b"Laptop" in response.data


def test_add_product(client, monkeypatch):
    added_products = []

    monkeypatch.setattr(
        main.inventory,
        "add_product",
        lambda product: added_products.append(product)
    )

    response = client.post("/add", data={
        "product_id": "1",
        "name": "Laptop",
        "price": "15000",
        "quantity": "10"
    })

    assert response.status_code == 302
    assert len(added_products) == 1


def test_add_product_invalid(client, monkeypatch):
    def raise_error(product):
        raise ValueError("Product already exists")

    monkeypatch.setattr(
        main.inventory,
        "add_product",
        raise_error
    )

    response = client.post("/add", data={
        "product_id": "1",
        "name": "Laptop",
        "price": "15000",
        "quantity": "10"
    })

    assert response.status_code == 302


def test_delete_product(client, monkeypatch):
    monkeypatch.setattr(
        main.inventory,
        "remove_product",
        lambda product_id: None
    )

    response = client.post("/delete/1")

    assert response.status_code == 302


def test_delete_product_not_found(client, monkeypatch):
    def raise_error(product_id):
        raise ValueError("Product not found")

    monkeypatch.setattr(
        main.inventory,
        "remove_product",
        raise_error
    )

    response = client.post("/delete/999")

    assert response.status_code == 302


def test_update_product(client, monkeypatch):
    updated_products = []

    monkeypatch.setattr(
        main.inventory,
        "update_product",
        lambda product_id, price, quantity:
            updated_products.append((product_id, price, quantity))
    )

    response = client.post("/update/1", data={
        "price": "18000",
        "quantity": "15"
    })

    assert response.status_code == 302
    assert updated_products == [(1, 18000, 15)]


def test_update_product_invalid(client, monkeypatch):
    def raise_error(product_id, price, quantity):
        raise ValueError("Price must be greater than zero")

    monkeypatch.setattr(
        main.inventory,
        "update_product",
        raise_error
    )

    response = client.post("/update/1", data={
        "price": "0",
        "quantity": "10"
    })

    assert response.status_code == 302
