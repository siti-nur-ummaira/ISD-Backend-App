# Test case 1: Valid item ID
def test_get_item_valid(mock_item_service):
    item_id = "1"
    expected_output = {
        "id": "1",
        "name": "Apple",
        "price": 0.5
    }

    response = mock_item_service.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json() == expected_output

# Test case 2: Invalid item ID
def test_get_item_invalid(mock_item_service):
    item_id = "999"

    response = mock_item_service.get(f"/items/{item_id}")
    assert response.status_code == 404
    assert response.json() == {"detail": f"Item with ID {item_id} not found"}

# Test case 3: Empty item ID
def test_get_item_empty_id(mock_item_service):
    item_id = " "

    response = mock_item_service.get(f"/items/{item_id}")
    assert response.status_code == 404
    assert response.json() == {"detail": f"Item with ID {item_id} not found"}