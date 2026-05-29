import json
import os
from fastapi import APIRouter

router = APIRouter()

TEXT_FILE = "app/storage/uploaded_texts.json"
IMAGE_DIR = "app/storage/images"


@router.get("/metrics")
def get_metrics():
    text_count = 0
    image_count = 0

    if os.path.exists(TEXT_FILE):
        with open(TEXT_FILE, "r", encoding="utf-8") as file:
            text_count = len(json.load(file))

    if os.path.exists(IMAGE_DIR):
        image_count = len(os.listdir(IMAGE_DIR))

    return {
        "total_text_documents": text_count,
        "total_images": image_count,
        "backend_status": "active",
        "retrieval_engine": "FAISS + CLIP + Sentence Transformers planned"
    }