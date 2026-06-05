from fastapi import HTTPException
import pytest
from typing import List, Optional
from fastapi.testclient import TestClient
from app.main import app, get_item_service, Item

# Mock service for testing
class MockItemService:
    def __init__(self):
        self.items = [
            {"id": "1", "name": "Apple", "price": 0.5},
            {"id": "2", "name": "Banana", "price": 0.3},
            {"id": "3", "name": "Orange", "price": 0.8},
            {"id": "4", "name": "Mango", "price": 1.5},
            {"id": "5", "name": "Grapes", "price": 2.0}
        ]
    
    def _load_items(self):
        return self.items
    
    def _save_items(self):
        pass # No actual file operations needed for the mock service
    
    # Get all items
    def get_all_items(self) -> List[dict]:
        return self.items
    
    # Get item by ID
    def get_item(self, item_id: str) -> Optional[dict]:
        for item in self.items:
            if item["id"] == item_id:
                return item
        return None
    
    # Add a new item
    def add_item(self, item: Item) -> dict:
        if self.get_item(item.id) is not None:
            raise HTTPException(status_code=400, detail=f"Item with ID {item.id} already exists")
        
        item_dict = item.model_dump()
        self.items.append(item_dict)
        self._save_items()
        return item_dict
    
    # Delete item by ID
    def delete_item(self, item_id: str) -> bool:
        item_to_delete = self.get_item(item_id)
        if item_to_delete is None:
            raise HTTPException(status_code=404, detail=f"Item with ID {item_id} not found")
    
        self.items = [item for item in self.items if item["id"] != item_id]
        self._save_items()
        return True

@pytest.fixture
def mock_item_service():
    # Create an instance of the mock service
    mock_service = MockItemService()
    
    # Inject mock service into the app by overriding the actual service
    app.dependency_overrides[get_item_service] = lambda: mock_service

    # Pass test client to the test function
    with TestClient(app) as test_client:
        yield test_client

    # Clean up after tests
    app.dependency_overrides.clear()
