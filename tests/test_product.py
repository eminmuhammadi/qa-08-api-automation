import pytest

PRODUCTS_ENDPOINT = "/products"


@pytest.mark.parametrize(
    "i, title",
    [
        (0, "Fjallraven - Foldsack No. 1 Backpack, Fits 15 Laptops"),
        (1, "Mens Casual Premium Slim Fit T-Shirts "),
        (2, "Mens Cotton Jacket"),
    ],
)
def test_verify_that_users_can_see_product_title_in_products_list(
    fakestore_api, i, title
):
    response = fakestore_api.get(PRODUCTS_ENDPOINT)

    assert response.json()[i]["title"] == title


@pytest.mark.tags("new_product")
def test_2ci_test(fakestore_api):
    body = {
        "title": "string",
        "price": 5216.826663169339,
        "description": "string",
        "category": "string",
        "image": "http://fNxzZkEQrJUNFJFbrgQTZVuJHQvRzys.ifmyb-K5-d.+TUy5gmmecQz1nfK",
    }

    response = fakestore_api.post(PRODUCTS_ENDPOINT, data=body)

    assert response.status == 201


def update_product(fakestore_api):
    id = 1
    body = {
        "title": "string",
        "price": 0.1,
        "description": "string",
        "category": "string",
        "image": "http://example.com",
    }

    response = fakestore_api.put(f"{PRODUCTS_ENDPOINT}/{id}", data=body)
    ## response = fakestore_api.patch(f"{PRODUCTS_ENDPOINT}/{id}", data=body)

    assert response.status == 200

def delete_product(fakestore_api):
    id = 1
    response = fakestore_api.delete(f"{PRODUCTS_ENDPOINT}/{id}")

    assert response.status == 200