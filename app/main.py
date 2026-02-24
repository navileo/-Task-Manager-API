from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.docs import get_swagger_ui_html
from app.routers import tasks
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="A simple CRUD API built with FastAPI + SQLAlchemy + PostgreSQL",
    version="1.0.0",
    docs_url=None,
)

app.include_router(tasks.router)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/docs", include_in_schema=False)
def custom_docs():
    return get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="Task Manager API - Docs",
        swagger_css_url="/static/custom-swagger.css",
    )

@app.get("/")
def root():
    return {"message": "Task Manager API is running 🚀"}
