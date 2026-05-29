import json
import os
from fastapi import APIRouter

from app.services.embedding_service import get_text_embedding, get_image_embedding
from app.services.faiss_service import (
    build_faiss_index,
    save_index,
    TEXT_INDEX_PATH,
    TEXT_META_PATH,
    IMAGE_INDEX_PATH,
    IMAGE_META_PATH
)

router = APIRouter()

DATASET_TEXT_FILE = "app/dataset/documents.json"
DATASET_IMAGE_DIR = "app/dataset/images"


@router.post("/build")
def build_index():
    text_count = build_text_index()
    image_count = build_image_index()

    return {
        "message": "FAISS indexes built successfully from preloaded dataset",
        "text_documents_indexed": text_count,
        "images_indexed": image_count,
        "dataset_source": "app/dataset"
    }


def build_text_index():
    if not os.path.exists(DATASET_TEXT_FILE):
        return 0

    with open(DATASET_TEXT_FILE, "r", encoding="utf-8") as file:
        documents = json.load(file)

    vectors = []
    metadata = []

    for document in documents:
        combined_text = f"{document['title']} {document['content']}"
        vector = get_text_embedding(combined_text)

        vectors.append(vector)
        metadata.append({
            "id": document["id"],
            "title": document["title"],
            "display_name": document["title"],
            "content": document["content"],
            "category": document.get("category", "general"),
            "file_type": "text",
            "source": "preloaded_dataset"
        })

    if not vectors:
        return 0

    index = build_faiss_index(vectors)
    save_index(index, metadata, TEXT_INDEX_PATH, TEXT_META_PATH)

    return len(metadata)


def build_image_index():
    if not os.path.exists(DATASET_IMAGE_DIR):
        return 0

    vectors = []
    metadata = []

    for file_name in os.listdir(DATASET_IMAGE_DIR):
        if not file_name.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            continue

        image_path = os.path.join(DATASET_IMAGE_DIR, file_name)
        vector = get_image_embedding(image_path)

        display_name = file_name.rsplit(".", 1)[0].replace("_", " ").title()

        vectors.append(vector)
        metadata.append({
            "id": file_name.rsplit(".", 1)[0],
            "title": file_name,
            "display_name": display_name,
            "file_type": "image",
            "image_path": image_path,
            "content": display_name,
            "source": "preloaded_dataset"
        })

    if not vectors:
        return 0

    index = build_faiss_index(vectors)
    save_index(index, metadata, IMAGE_INDEX_PATH, IMAGE_META_PATH)

    return len(metadata)