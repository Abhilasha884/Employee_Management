#Employee Management API

## Project Description
The project is REST API built using FastAPI to manage employee records.It manages various CRUD operation using FastAPI 

## Technology Used
python==3.13
fastapi==0.139.0
uvicorn==0.51.0
pydantic==2.13.4
pydantic_core==2.46.4
email-validator==2.3.0

## Project Structure
Employee_ManagementAPI/
│
├── application/
│   ├── __init__.py
│   ├── main.py
│   ├── routes.py
│   ├── model.py
│   ├── database.py
│
├── requirements.txt
├── README.md
└── postman_collection.json

## Installation

1.Create and activate virtual environment
2.Install dependencies
3.Run the application
```bash
uvicorn application.main:app --reload
```
The api will be available at
http://127.0.0.1:8000

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

## API Endpoints

### Get All Employees

**GET**

```
/employee
```

---

### Get Employee by ID

**GET**

```
/employee/{ID}
```

Example

```
GET /employee/1
```

---

### Search Employees

**GET**

```
/employee/search
```

Query Parameters

- Dept
- min_salary
- max_salary

Example

```
GET /employee/search?Dept=IT&min_salary=5000
```

---

### Create Employee

**POST**

```
/employee/create
```
---

### Update Employee

**PUT**

```
/employee/update?ID={ID}
```

Example

```
PUT /employee/update?ID=1
```

Sample Request

```json
{
    "ID": 1,
    "Name": "Joy",
    "email": "joy@gmail.com",
    "password": "abc123",
    "Dept": "HR",
    "salary": 12000
}
```

Sample Success Response

```json
{
    "status": "success",
    "message": "Employee updated"
}
```

---

### Delete Employee

**DELETE**

```
/employee/delete?ID={ID}
```

Example

```
DELETE /employee/delete?ID=1
```

Sample Success Response

```json
{
    "status": "success",
    "message": "Employee deleted successfully"
}
```


## Sample Success Response

```json
{
    "status": "success",
    "message": "Employee fetched successfully",
    "data": {
        "ID": 1,
        "Name": "Joy",
        "Dept": "IT",
        "salary": 8000
    }
}
```

## Sample Error Response

```json
{
    "detail": "Employee not found"
}
```

## CORS Configuration

Allowed Origins

- http://localhost:3000
- http://127.0.0.1:5500

Allowed Methods

- GET
- POST
- PUT
- DELETE

---

## Postman Collection

The Postman collection is included as:

```
postman_collection.json
```