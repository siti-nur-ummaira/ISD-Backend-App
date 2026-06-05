# Test case 1: Adding a new item with a unique ID
def test_add_item_unique_id(mock_item_service):
    new_item = {
        "id": "8",
        "name": "Pineapple",
        "price": 2.5
    }
    
    expected_output = {"message": f"Item {new_item['id']}, {new_item['name']}, {new_item['price']} added"}
    
    response = mock_item_service.post("/items/", json=new_item)
    assert response.status_code == 200
    assert response.json() == expected_output

# Test case 2: Adding an item with an existing ID
def test_add_item_existing_id(mock_item_service):
    existing_item = {
        "id": "1", # ID already exists in items.json
        "name": "Apple",
        "price": 0.5
    }
    
    response = mock_item_service.post("/items/", json=existing_item)
    assert response.status_code == 400
    assert response.json() == {"detail": f"Item with ID {existing_item['id']} already exists"}

# Test case 3: Adding an item without the ID field
def test_add_item_missing_id(mock_item_service):
    new_item = {
        "name": "Lemon",
        "price": 1.30
    }
    
    response = mock_item_service.post("/items/", json=new_item)
    assert response.status_code == 422
    assert response.json() == {
        "detail": [
            {
            "type": "missing",
            "loc": [
                "body",
                "id"
            ],
            "msg": "Field required",
            "input": {
                "name": "Lemon",
                "price": 1.3
            }
            }
        ]
    }

# Test case 4: Adding an item without the name field
def test_add_item_missing_name(mock_item_service):
    new_item = {
        "id": "9",
        "price": 1.30
    }
    
    response = mock_item_service.post("/items/", json=new_item)
    assert response.status_code == 422
    assert response.json() == {
        "detail": [
            {
            "type": "missing",
            "loc": [
                "body",
                "name"
            ],
            "msg": "Field required",
            "input": {
                "id": "9",
                "price": 1.3
            }
            }
        ]
    }

# Test case 5: Adding an item without the price field
def test_add_item_missing_price(mock_item_service):
    new_item = {
        "id": "10",
        "name": "Lemon"
    }
    
    response = mock_item_service.post("/items/", json=new_item)
    assert response.status_code == 422
    assert response.json() == {
        "detail": [
            {
            "type": "missing",
            "loc": [
                "body",
                "price"
            ],
            "msg": "Field required",
            "input": {
                "id": "10",
                "name": "Lemon"
            }
            }
        ]
    }
    
# Test case 6: Adding an item with empty ID
def test_add_item_empty_id(mock_item_service):
    new_item = {
        "id": "",
        "name": "Lemon",
        "price": 1.30
    }
    
    response = mock_item_service.post("/items/", json=new_item)
    assert response.status_code == 422
    assert response.json() == {
        "detail": [
            {
            "type": "string_too_short",
            "loc": [
                "body",
                "id"
            ],
            "msg": "String should have at least 1 character",
            "input": "",
            "ctx": {
                "min_length": 1
            }
            }
        ]
    }

# Test case 7: Adding an item with negative price
def test_add_item_negative_price(mock_item_service):
    new_item = {
        "id": "11",
        "name": "Peach",
        "price": -1.0
    }
    
    response = mock_item_service.post("/items/", json=new_item)
    assert response.status_code == 422
    assert response.json() == {
        "detail": [
            {
            "type": "greater_than",
            "loc": [
                "body",
                "price"
            ],
            "msg": "Input should be greater than 0",
            "input": -1,
            "ctx": {
                "gt": 0
            }
            }
        ]
    }

# Test case 8: Adding an item with zero price
def test_add_item_zero_price(mock_item_service):
    new_item = {
        "id": "12",
        "name": "Cherry",
        "price": 0.0
    }
    
    response = mock_item_service.post("/items/", json=new_item)
    assert response.status_code == 422
    assert response.json() == {
        "detail": [
            {
            "type": "greater_than",
            "loc": [
                "body",
                "price"
            ],
            "msg": "Input should be greater than 0",
            "input": 0,
            "ctx": {
                "gt": 0
            }
            }
        ]
    }

# Test case 9: Adding an item with non-numeric price
def test_add_item_non_numeric_price(mock_item_service):
    new_item = {
        "id": "13",
        "name": "Kiwi",
        "price": "free"
    }
    
    response = mock_item_service.post("/items/", json=new_item)
    assert response.status_code == 422
    assert response.json() == {
        "detail": [
            {
            "type": "float_parsing",
            "loc": [
                "body",
                "price"
            ],
            "msg": "Input should be a valid number, unable to parse string as a number",
            "input": "free"
            }
        ]
    }

# Test case 10: Adding an item with empty name
def test_add_item_empty_name(mock_item_service):
    new_item = {
        "id": "14",
        "name": "",
        "price": 1.30
    }
    
    response = mock_item_service.post("/items/", json=new_item)
    assert response.status_code == 422
    assert response.json() == {
        "detail": [
            {
            "type": "string_too_short",
            "loc": [
                "body",
                "name"
            ],
            "msg": "String should have at least 1 character",
            "input": "",
            "ctx": {
                "min_length": 1
            }
            }
        ]
    }