# 🏥 Patient Management API

A beginner-friendly REST API built using **FastAPI** and **Pydantic** for managing patient records.

The project demonstrates CRUD operations, request validation, JSON file handling, and automatic BMI calculation.

---

## Features

- Create a patient
- Get all patients
- Get patient by ID
- Update patient details
- Delete patient
- Automatic BMI calculation
- Input validation using Pydantic
- Interactive Swagger UI

---

## Tech Stack

- Python
- FastAPI
- Pydantic
- JSON (File Storage)
- Uvicorn

---

## Project Structure

```
patient-management-api-fastapi/
│
├── main.py
├── patient.json
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/patient-management-api-fastapi.git
```

For creating your virtual environment

```bash
python -m venv your-virtual-env-name
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the project

```bash
uvicorn main:app --reload
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Welcome endpoint |
| GET | /data | Get all patients |
| GET | /patient/{id} | Get patient by ID |
| POST | /create | Create a patient |
| PUT | /update/{id} | Update patient |
| DELETE | /delete/{id} | Delete patient |

---

## Example Patient

```json
{
  "id": 1,
  "name": "Ananya",
  "age": 23,
  "gender": "Female",
  "city": "Kathmandu",
  "contact": "9800000000",
  "email": "ananya@email.com",
  "height": 1.65,
  "weight": 55
}
```

---

## Learning Outcomes

Through this project I learned:

- REST API development
- FastAPI routing
- Request validation with Pydantic
- CRUD operations
- Working with JSON as a lightweight database
- HTTP status codes
- API testing using Swagger UI

---

## Future Improvements

- SQLite/PostgreSQL integration
- SQLAlchemy ORM
- Authentication using JWT
- Docker support
- Pagination and filtering
