# Task Manager API

A RESTful CRUD API built with **FastAPI**, **SQLAlchemy ORM**, and **PostgreSQL**.  
Auto-generates interactive Swagger docs at `/docs`.

---

## Tech Stack

| Layer      | Technology                  |
|------------|-----------------------------|
| Framework  | FastAPI (Python 3.x)        |
| ORM        | SQLAlchemy                  |
| Database   | PostgreSQL                  |
| Validation | Pydantic                    |
| Server     | Uvicorn (ASGI)              |
| Config     | python-dotenv               |

---

## Project Structure

```
task-manager-api/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app entry point
│   ├── database.py      # DB connection & session
│   ├── models.py        # SQLAlchemy table models
│   ├── schemas.py       # Pydantic request/response schemas
│   ├── crud.py          # DB operations (Create, Read, Update, Delete)
│   └── routers/
│       └── tasks.py     # API route handlers
├── .env                 # Environment variables (not committed to git)
├── requirements.txt
└── README.md
```

---

## Local Setup

### 1. Clone the repo
```bash
git clone https://github.com/your-username/task-manager-api.git
cd task-manager-api
```

### 2. Create a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Create a `.env` file in the root directory:
```
DATABASE_URL=postgresql://username:password@localhost:5432/taskdb
```

> Make sure PostgreSQL is running locally and the database `taskdb` exists:
> ```sql
> CREATE DATABASE taskdb;
> ```

### 5. Run the app
```bash
uvicorn app.main:app --reload
```

App runs at: **http://localhost:8000**  
Swagger UI: **http://localhost:8000/docs**  
ReDoc: **http://localhost:8000/redoc**

---

## API Endpoints

| Method | Endpoint        | Description          |
|--------|-----------------|----------------------|
| GET    | `/`             | Health check         |
| GET    | `/tasks/`       | Get all tasks        |
| GET    | `/tasks/{id}`   | Get task by ID       |
| POST   | `/tasks/`       | Create a new task    |
| PUT    | `/tasks/{id}`   | Update a task        |
| DELETE | `/tasks/{id}`   | Delete a task        |

---

## Example Requests

### Create a task
```json
POST /tasks/
{
  "title": "Learn FastAPI",
  "description": "Build a CRUD app with SQLAlchemy"
}
```

### Response
```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "description": "Build a CRUD app with SQLAlchemy",
  "completed": false,
  "created_at": "2026-02-24T10:00:00Z"
}
```

### Update a task
```json
PUT /tasks/1
{
  "completed": true
}
```

### Delete a task
```
DELETE /tasks/1
→ 204 No Content
```

---

## Deployment (Render)

1. Push code to GitHub
2. Go to [render.com](https://render.com) → New → Web Service → connect repo
3. Add PostgreSQL database on Render (free tier)
4. Set environment variable: `DATABASE_URL` (copy from Render DB dashboard)
5. Build command: `pip install -r requirements.txt`
6. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
7. Deploy 🚀

---

## Key Concepts Demonstrated

- **FastAPI** route decorators and dependency injection (`Depends`)
- **SQLAlchemy ORM** — Python class → PostgreSQL table mapping
- **Pydantic schemas** — separate request validation from DB models
- **Session management** — one DB session per request lifecycle
- **HTTP status codes** — 201 Created, 204 No Content, 404 Not Found
- **Auto-generated OpenAPI docs** — Swagger UI at `/docs`
