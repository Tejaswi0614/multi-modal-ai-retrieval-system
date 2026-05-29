from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from app.routes.upload_routes import router as upload_router
from app.routes.search_routes import router as search_router
from app.routes.index_routes import router as index_router
from app.routes.metrics_routes import router as metrics_router
from app.routes.data_routes import router as data_router

app = FastAPI(
    title="Multi-Modal AI Retrieval System",
    description="Backend service for text, image, and hybrid semantic retrieval",
    version="1.0.0"
)

os.makedirs("app/dataset/images", exist_ok=True)
os.makedirs("app/storage/images", exist_ok=True)

app.mount(
    "/images",
    StaticFiles(directory="app/dataset/images"),
    name="images"
)

app.mount(
    "/uploaded-images",
    StaticFiles(directory="app/storage/images"),
    name="uploaded-images"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router, prefix="/upload", tags=["Upload"])
app.include_router(search_router, prefix="/search", tags=["Search"])
app.include_router(index_router, prefix="/index", tags=["Index"])
app.include_router(metrics_router, tags=["System"])
app.include_router(data_router, prefix="/data", tags=["Dataset"])


@app.get("/health")
def health_check():
    return {
        "status": "running",
        "service": "multi-modal-ai-retrieval-backend"
    }