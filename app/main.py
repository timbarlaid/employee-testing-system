from fastapi import FastAPI
from contextlib import asynccontextmanager
import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting Employee Testing System...")
    yield
    print("Shutting down Employee Testing System...")


app = FastAPI(
    title="Employee Testing System API",
    description="Система для тестирования сотрудников предприятия",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)


@app.get("/")
async def root():
    return {
        "message": "Employee Testing System API is running!",
        "status": "OK",
        "docs": "Visit /docs for Swagger UI",
        "redoc": "Visit /redoc for ReDoc documentation"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": "2024-01-01T00:00:00Z"}


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )