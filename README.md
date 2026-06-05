# Backend Assignment

A RESTful API built with Python and FastAPI. This application implements in-memory JSON data management, structured request validation, automated logging middleware, and inversion of control via Dependecy Injection.

---

## Directory Tree
```text
.
├── app
│   ├── __init__.py
│   ├── items.json           # In-memory storage file
│   └── main.py              # Core FastAPI application & business logic
├── tests
│   ├── __init__.py
│   ├── conftest.py          # Mock testing fixtures & overrides
│   ├── test_add_item.py     # Unit tests for the POST endpoint
│   ├── test_delete_item.py  # Unit tests for the DELETE endpoint
│   └── test_get_item.py     # Unit tests for the GET endpoints
├── DEPLOYMENT.md            # Cloud deployment writeup (Google Cloud Run)
├── README.md                # Project documentation
└── requirements.txt         # Application dependencies
```

## Task Fulfilment Mapping
- **Task 1: Backend API with Endpoints**
    - `GET /items`: Fetches full list of items.
    - `GET /items/{item_id}`: Retrieves a specific item object based on its unique ID string. It raises a `404 Not Found` exception if the ID is missing.
    - `POST /items/`: Accepts and processes a new item.
    - `DELETE /items/{item_id}`: Removes an existing object from memory by ID.
- **Task 2: Centralised Request Logging**
    - Implemented via an asynchronous HTTP middleware layer in `app/main.py`.
    - Intercepts incoming requests to log the HTTP method, targeted URL, resulting response status code and total processing latency.
- **Task 3: Stict Input Validation**
    - Using Pydantic's data validation model (`Item` schema).
    - Enforces type safety constraints, making sure item names and IDs are non-empty strings and item prices are numeric values strictly greater than zero.
    - Rejects malformed inputs dynamically with `422 Unprocessable Entity` responses.
- **Task 4: Automated Test Coverage**
    - The test suite is provided unders the `tests/` directory.
    - Validates happy path behaviours, edge cases, and error handlers.
- **Task 5: Dependency Injection Architecture**
    - Utlises FastAPI's native `Depends` validation system to inject an `ItemService` isntance into the endpoint routers.
    - Decouples infrastructure layer from data state manipiulation and business logic.
- **Bonus Task: Cloud Deployment Plan**
    - A full, step-by-step implementation guide detailing serverless containerisation via Google Cloud Run as been prepared in this file: `DEPLOYMENT.md`.

## Local Setup & Installation

### Prerequisites
* Python 3.10 or higher

### 1. Clone the repository & navigate
```bash
git clone <url>
cd "repo name"
```

### 2. Set up a virtual environment
```bash
# Create the virtual environment
python -m venv venv

# Activate the virtual environment
source venv/bin/activate # on macOS/Linus
venv\Scripts\activate # on Windows (Command Prompt)
.\venv\Scripts\activate # on Windows (PowerShell)
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the application
```bash
uvicorn app.main:app --reload
```
Once started, the API will be available at `http://127.0.0.1:8000`.
- Access `http://127.0.0.1:8000/docs` to test endpoints directly from your browser with Swagger UI

## Executing Unit Tests
The test suite leverages pytest and httpx to simulate API execution without spinning up a live server instance.
To run all unit tests, execute the following command from the root directory:
```bash
pytest

# Or this version, if you want the individual test names and execution statuses:
pytest -v
```
To run the test for a specific API call, execute these commands instead:
```bash
pytest test_get_item.py
pytest test_add_item.py
pytest test_delete_item.py
```