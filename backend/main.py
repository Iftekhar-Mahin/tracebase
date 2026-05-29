import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.config import settings
from backend.database import engine, Base
from backend.api import projects, commits, dashboard, search, notes

# Automatically create tables for SQLite/Postgres on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="Tracebase - Developer Memory & Repository Intelligence Platform API",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Set up CORS middleware for dev environment
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In development we allow all; for local-first this is perfect
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(projects.router, prefix=settings.API_V1_STR)
app.include_router(commits.router, prefix=settings.API_V1_STR)
app.include_router(dashboard.router, prefix=settings.API_V1_STR)
app.include_router(search.router, prefix=settings.API_V1_STR)
app.include_router(notes.router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root():
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "version": "0.1.0"
    }

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
