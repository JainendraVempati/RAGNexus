
from contextlib import asynccontextmanager
from fastapi import FastAPI

from backend.app.database.mongodb import (
    connect_mongodb,
    close_mongodb
)

from backend.app.api.document_routes import router as document_router


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Application startup
    connect_mongodb()

    yield  # Application runs here

    # Application shutdown
    close_mongodb()


app = FastAPI(
    title="RAG Nexus",
    description="A Modular Multimodal Agentic RAG Platform",
    version="1.0.0",
    lifespan=lifespan
)


# Register API routers
app.include_router(document_router)


@app.get("/")
def home():

    return {
        "project": "RAG Nexus",
        "status": "running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }
