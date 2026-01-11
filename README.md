## 📌 Project Title

**Order Fulfillment Engine – Python Backend**

---

## 🔍 Overview

A state-driven backend system that simulates real-world e-commerce order processing.
The system enforces strict lifecycle rules and records every status transition for audit and tracking.

---

## ⚙️ Key Features

* Order lifecycle management using finite state machine logic
* Strict state transition validation
* Persistent status timeline for each order
* Clean separation of routes, services, and models
* Auto-documented APIs via Swagger

---

## 🔄 Order Lifecycle

```
CREATED → PAID → PACKED → SHIPPED → DELIVERED
```

Invalid transitions are rejected at the service layer.

---

## 🧠 System Design Highlights

* Business logic isolated in service layer
* Enum-based state control
* Audit-friendly status history table
* ORM-based persistence using SQLAlchemy
* API contracts enforced using Pydantic schemas

---

## 🛠 Tech Stack

* Python
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic

---

## 🚀 Getting Started

### 1. Clone repository

```bash
git clone <repo-url>
cd order-fulfillment-engine
```

### 2. Setup virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run server

```bash
uvicorn app.main:app --reload
```

### 5. Open Swagger

```
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoints

| Method | Endpoint              | Description          |
| ------ | --------------------- | -------------------- |
| POST   | /orders               | Create order         |
| POST   | /orders/{id}/pay      | Pay order            |
| POST   | /orders/{id}/pack     | Pack order           |
| POST   | /orders/{id}/ship     | Ship order           |
| POST   | /orders/{id}/deliver  | Deliver order        |
| GET    | /orders/{id}/timeline | Order status history |

---

## 🧪 Validation Rules

* Order cannot be paid twice
* Order cannot be packed before payment
* Order cannot be shipped before packing
* Order cannot be delivered before shipping

---

## 🎯 Why This Project

This project demonstrates backend system design, business rule enforcement, and adaptability across programming languages by applying production-grade backend concepts using Python.
