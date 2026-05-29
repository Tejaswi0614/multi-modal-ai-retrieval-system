import json
import os
from fastapi import APIRouter

router = APIRouter()

DATASET_TEXT_FILE = "app/dataset/documents.json"
DATASET_IMAGE_DIR = "app/dataset/images"
TEXT_INDEX_FILE = "app/storage/text_index.faiss"
IMAGE_INDEX_FILE = "app/storage/image_index.faiss"


@router.get("/overview")
def dataset_overview():
    text_count = 0
    image_count = 0

    if os.path.exists(DATASET_TEXT_FILE):
        with open(DATASET_TEXT_FILE, "r", encoding="utf-8") as file:
            text_count = len(json.load(file))

    if os.path.exists(DATASET_IMAGE_DIR):
        image_count = len([
            file for file in os.listdir(DATASET_IMAGE_DIR)
            if file.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))
        ])

    return {
        "dataset_mode": "preloaded_dataset",
        "text_documents": text_count,
        "dataset_images": image_count,
        "text_dataset_path": DATASET_TEXT_FILE,
        "image_dataset_path": DATASET_IMAGE_DIR,
        "text_index_path": TEXT_INDEX_FILE,
        "image_index_path": IMAGE_INDEX_FILE,
        "message": "This project uses preloaded dataset files. Upload is optional."
    }