# Dockerized API Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Pytest](https://img.shields.io/badge/Test%20Framework-Pytest-green)
![Docker](https://img.shields.io/badge/Container-Docker-blue)
![API Testing](https://img.shields.io/badge/Testing-REST%20API-orange)
![CI](https://github.com/abubakarsaadat1194/docker-api-test-framework/actions/workflows/api-tests.yml/badge.svg)
A scalable **API test automation framework** built using **Python, Pytest, and Docker** to validate REST APIs running in a containerized environment.

The project demonstrates **modern SDET testing practices**, including layered architecture, schema validation, dynamic test data generation, retry logic, and performance validation.

---

# Key Features

• API automation using **Python + Pytest**  
• **Dockerized REST API** for isolated test environments  
• Layered framework architecture (Client → Service → Test)  
• **Dynamic test data generation** using Faker  
• **API response schema validation** using Pydantic  
• **API response performance validation**  
• **Retry logic and timeout handling**  
• Structured logging for debugging test runs  

---

# Project Structure

    docker-api-test-framework
    │
    ├── clients
    │   └── api_client.py
    │
    ├── services
    │   └── user_service.py
    │
    ├── models
    │   └── user_model.py
    │
    ├── factories
    │   └── user_factory.py
    │
    ├── utils
    │   ├── config.py
    │   └── performance.py
    │
    ├── tests
    │   └── test_users.py
    │
    ├── docker
    │   ├── docker-compose.yml
    │   └── db.json
    │
    ├── pytest.ini
    └── requirements.txt

---

# Framework Architecture

    Pytest Tests
        │
        ▼
    Service Layer
        │
        ▼
    API Client
        │
        ▼
    Dockerized REST API

Supporting components:

Factories → Generate dynamic test data  
Models → Validate API response schema  
Utils → Performance validation and configuration  

---

# Dockerized API Server

The project uses **JSON Server** inside Docker to simulate a REST API.

The database is defined in:

    docker/db.json

Example data:

    {
      "users": [
        {
          "id": 1,
          "name": "John Doe",
          "email": "john@example.com"
        }
      ]
    }

Docker automatically generates REST endpoints:

    GET /users
    GET /users/1
    POST /users

---

# Starting the API Server

Navigate to the docker directory:

    cd docker

Run the container:

    docker compose up

The API will be available at:

    http://localhost:3000/users

---

# Code Explanation

## 1. API Client

File:

    clients/api_client.py

The API client is responsible for **all HTTP communication with the API**.

It provides reusable methods for sending requests.

Example:

    class APIClient:

        @staticmethod
        def get(endpoint):
            url = f"{BASE_URL}{endpoint}"
            response = requests.get(url)
            return response

Responsibilities:

• Sending GET and POST requests  
• Logging API requests  
• Handling retries and timeouts  

---

## 2. Service Layer

File:

    services/user_service.py

The service layer represents **business operations** of the API.

Instead of calling HTTP requests directly in tests, the tests call service methods.

Example:

    class UserService:

        @staticmethod
        def get_all_users():
            return APIClient.get("/users")

        @staticmethod
        def get_user(user_id):
            return APIClient.get(f"/users/{user_id}")

Benefits:

• Clean separation of test logic and API logic  
• Easier maintenance of API endpoints  

---

## 3. Data Factory

File:

    factories/user_factory.py

Factories generate **dynamic test data** using Faker.

Example:

    class UserFactory:

        @staticmethod
        def create():
            return {
                "name": fake.name(),
                "email": fake.email()
            }

Benefits:

• Avoid hardcoded test data  
• Generate realistic user information  

---

## 4. Schema Validation

File:

    models/user_model.py

Uses **Pydantic** to validate API response structure.

Example:

    class User(BaseModel):
        id: int
        name: str
        email: str

This ensures that API responses follow the **expected schema**.

---

## 5. Performance Validation

File:

    utils/performance.py

Used to verify API response performance.

Example:

    def validate_response_time(response):

        response_time = response.elapsed.total_seconds()

        assert response_time < 1

This ensures the API responds within acceptable time limits.

---

# Example Test

File:

    tests/test_users.py

Example test:

    def test_get_all_users():

        response = UserService.get_all_users()

        validate_response_time(response)

        assert response.status_code == 200

        users = response.json()

        assert len(users) > 0

This test validates:

• API availability  
• Response status  
• Response performance  
• Response data integrity  

---

# Running Tests

Install dependencies:

    pip install -r requirements.txt

Run tests:

    pytest -v

Example output:

    test_get_all_users PASSED
    test_get_single_user PASSED
    test_create_user PASSED

---

# Technologies Used

Python  
Pytest  
Requests  
Docker  
Faker  
Pydantic  

---

# Author

Abu Bakar Saadat  
Software Quality Assurance Engineer  
Munich, Germany

LinkedIn  
https://linkedin.com/in/abu-bakar-saadat-b142bb103

GitHub  
https://github.com/abubakarsaadat1194