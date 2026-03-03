from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''

#fixture to create a unique pet
import pytest
import uuid
import api_helpers

@pytest.fixture
def new_pet():
    unique_id = int(uuid.uuid4().int % 1000000)  # Unique 6-digit ID
    pet_data = {
        "id": unique_id,
        "name": f"Pet-{unique_id}",
        "type": "dog",
        "status": "available"
    }

    response = api_helpers.post_api_data("/pets/", pet_data)
    assert response.status_code == 201, f"Failed to create pet: {response.text}"
    pet = response.json()
    yield pet
   

# fixture to create an order for the new pet
@pytest.fixture
def new_order(new_pet):
    order_data = {"pet_id": new_pet["id"]}
    response = api_helpers.post_api_data("/store/order", order_data)
    assert response.status_code == 201, f"Failed to create order: {response.text}"
    order = response.json()
    yield order

def test_patch_order_by_id(new_order):
    order_id = new_order["id"]

    # PATCH request to update status to 'sold'
    patch_data = {"status": "sold"}
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)

    # Validate response code
    assert response.status_code == 200

    # Validate response message
    response_json = response.json()
    assert_that(response_json["message"], contains_string("Order and pet status updated successfully"))

    # validate updated pet status via GET
    pet_id = new_order["pet_id"]
    pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    pet_json = pet_response.json()
    assert_that(pet_json["status"], is_("sold"))