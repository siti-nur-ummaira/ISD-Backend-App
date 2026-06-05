import json
import time
import logging
from fastapi import FastAPI, Request, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import Annotated, List, Optional
from pathlib import Path

# Set up logging
logging.basicConfig(level=logging.INFO) # Configure logging to display INFO level messages
logger = logging.getLogger(__name__) # Create a logger instance

app = FastAPI()

CURRENT_DIR = Path(__file__).parent # Get the directory of the current file
ITEMS_FILE = CURRENT_DIR / "items.json"

# Pydantic model for item validation
class Item(BaseModel):
    id: str = Field(..., description="The unique identifier for the item", min_length=1, json_schema_extra={"strip_whitespace": True})
    name: str = Field(..., description="The name of the item", min_length=1, json_schema_extra={"strip_whitespace": True})
    price: float = Field(..., gt=0, description="The price of the item")

class ItemService:
    def __init__(self):
        self.items_file = ITEMS_FILE # Path to the JSON file that stores the items        
        self._load_items() # Load items from the JSON file into memory

    # Load items from the JSON file
    def _load_items(self) -> List[dict]:
        with open(self.items_file, "r") as file:
            self.items = json.load(file)
        return self.items

    # Write items back to the JSON file
    def _save_items(self):
        with open(self.items_file, "w") as file:
            json.dump(self.items, file, indent=4)

    # Get all items
    def get_all_items(self) -> List[dict]:
        return self.items

    # Get an item by ID
    def get_item(self, item_id: str) -> Optional[dict]:
        for item in self.items:
            if item["id"] == item_id:
                return item
        return None
    
    # Add a new item
    def add_item(self, item: Item) -> dict:
        # Check if item with the same ID already exists
        if self.get_item(item.id) is not None:
            raise HTTPException(status_code=400, detail=f"Item with ID {item.id} already exists")
        
        # Convert the Pydantic model to a dictionary
        item_dict = item.model_dump()

        # Append the new item to the list
        self.items.append(item_dict)

        # Write the updated list back to the JSON file
        self._save_items()

        return item_dict
    
    # Delete an item
    def delete_item(self, item_id: str) -> bool:
        item_to_delete = self.get_item(item_id)
        if item_to_delete is None:
            raise HTTPException(status_code=404, detail=f"Item with ID {item_id} not found")

        # Remove the item from the list by filtering out the item to delete
        self.items = [item for item in self.items if item["id"] != item_id]

        # Save the updated list back to the JSON file
        self._save_items()

        return True
    
# Dependency injection for the item service
def get_item_service() -> ItemService:
    return ItemService()

# Re-usable alias for the item service dependency
ItemServiceDep = Annotated[ItemService, Depends(get_item_service)]

# API endpoints
# Get a list of JSON objects
@app.get("/items")
async def get_all_items(service: ItemServiceDep):
    return service.get_all_items()

# Get an object based on ID from a list of JSON objects
@app.get("/items/{item_id}")
async def get_item(item_id: str, service: ItemServiceDep):
    requested_item = service.get_item(item_id)
    
    # If the requested item is not found, raise a 404 error
    if requested_item is None:
        raise HTTPException(status_code=404, detail=f"Item with ID {item_id} not found")
    
    return requested_item

# Add a new object
@app.post("/items/")
async def add_item(item: Item, service: ItemServiceDep):
    added_item = service.add_item(item)
    return {f"message": f"Item {added_item['id']}, {added_item['name']}, {added_item['price']} added"}

# Delete an object
@app.delete("/items/{item_id}")
async def delete_item(item_id: str, service: ItemServiceDep):
    service.delete_item(item_id)
    return {f"message": f"Item {item_id} deleted"}

# Log all requests to the backend
@app.middleware("http")
async def log_requests(request: Request, call_next):
    # Start the timer to measure request processing time
    start_time = time.perf_counter()

    # Process the request and get the response
    response = await call_next(request)

    # Calculate the response time
    response_time = time.perf_counter() - start_time

    # Log the request method, URL, response status code, and response time
    logger.info(f"{request.method} {request.url} - {response.status_code} - {response_time:.4f} seconds")
    return response