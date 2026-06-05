# Test case 1: Deleting an existing item
def test_delete_item_valid_id(mock_item_service):
    item_id = "5" # ID of the item to delete

    expected_output = {f"message": f"Item {item_id} deleted"}

    response = mock_item_service.delete(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json() == expected_output

# Test case 2: Deleting a non-existing item
def test_delete_item_invalid_id(mock_item_service):
    item_id = "999" # Invalid item ID

    response = mock_item_service.delete(f"/items/{item_id}")
    assert response.status_code == 404
    assert response.json() == { "detail": f"Item with ID {item_id} not found"}

# Test case 3: Deleting an item that has already been deleted
def test_delete_item_already_deleted(mock_item_service):
    item_id = "5"

    # First deletion
    first_response = mock_item_service.delete(f"/items/{item_id}")
    assert first_response.status_code == 200

    # Second deletion
    second_response = mock_item_service.delete(f"/items/{item_id}")
    assert second_response.status_code == 404
    assert second_response.json() == {"detail": f"Item with ID {item_id} not found"}

# Test case 4: Deleting an item with an empty ID
def test_delete_item_empty_id(mock_item_service):
    item_id = " "

    response = mock_item_service.delete(f"/items/{item_id}")
    assert response.status_code == 404
    assert response.json() == {"detail": f"Item with ID {item_id} not found"}