# Data Structure Management Service

##  Overview

This project implements a **metadata management backend service** that allows defining and managing:

- **Datasets** – business entities such as `Customer`, `Order`
- **Data Elements** – individual fields within a dataset such as `email`, `date_of_birth`

The service focuses on **schema and metadata management**, not on storing actual business data records.

This assignment demonstrates:
- Thoughtful data modeling
- Clean backend architecture
- Proper validation and constraints
- REST API design
- Automated testing

---

## Tech Stack

| Component | Technology |
|--------|-----------|
| Language | Python |
| Framework | FastAPI |
| ORM | SQLAlchemy |
| Database | SQLite |
| Validation | Pydantic |
| Testing | Pytest |
| API Docs | Swagger / OpenAPI |



## Data Model

### Dataset
Represents a business entity.

| Field | Description |
|---|---|
| id | Primary key |
| name | Unique dataset name |
| description | Optional description |
| created_at | Creation timestamp |

### Data Element
Represents a field inside a dataset.

| Field | Description |
|---|---|
| id | Primary key |
| dataset_id | Foreign key to Dataset |
| name | Field name (unique per dataset) |
| data_type | Enum (string, integer, boolean, etc.) |
| is_required | Whether field is mandatory |
| is_pii | Whether field contains PII |
| created_at | Creation timestamp |

### Relationships
- One **Dataset** → Many **Data Elements**
- A **Data Element cannot exist without a Dataset**

### Database Constraints
- Dataset names are globally unique
- Data element names are unique **per dataset**
- Enforced at database level using unique constraints



## Functional Requirements Implemented

### Dataset Management
- Create a dataset
- List all datasets
- Retrieve a dataset including its data elements

### Data Element Management
- Add data elements to a dataset
- List data elements for a dataset



##  Design Decisions & Rationale

### Why Enums for Data Types?
- Prevents invalid values
- Improves API clarity
- Easy to extend

### Why Database-Level Constraints?
- Ensures data integrity
- Prevents race conditions
- Business rules enforced even outside API layer

### Why Separate Layers?
- `schemas.py` → API contracts & validation
- `crud.py` → business logic
- `models.py` → persistence
- `main.py` → routing and orchestration

This separation improves **maintainability and testability**.

---

##  Project Structure

```
data-structure-service/
├── app/
│   ├── main.py        # Application entry point
│   ├── database.py    # DB connection setup
│   ├── models.py      # ORM models
│   ├── schemas.py     # API schemas
│   ├── crud.py        # Business logic
│   └── tests/
│       └── test_api.py
├── requirements.txt
└── README.md
```

---

##  How to Run the Application

### 1. Create and activate virtual environment

```bash
python -m venv venv
venv\Scripts\activate    


### 2. Install dependencies

```bash
pip install -r requirements.txt


### 3. Start the server

```bash
uvicorn app.main:app --reload


Server will be available at:

http://127.0.0.1:8000


API documentation: http://127.0.0.1:8000/docs




## Running Tests

```bash
python -m pytest


### What the tests verify:
- Dataset creation API works
- Duplicate data elements within a dataset are not allowed



## Data Storage

- Data is persisted in a SQLite database file: `test.db`
- Located in the project root directory
- Data persists across server restarts










