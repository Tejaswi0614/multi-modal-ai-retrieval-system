import json
import os
import uuid
from fastapi import APIRouter, UploadFile, File
from app.models.schemas import TextUploadRequest

router = APIRouter()

TEXT_FILE = "app/storage/uploaded_texts.json"
IMAGE_DIR = "app/storage/images"

os.makedirs("app/storage", exist_ok=True)
os.makedirs(IMAGE_DIR, exist_ok=True)


@router.post("/text")
def upload_text(request: TextUploadRequest):
    text_id = str(uuid.uuid4())

    record = {
        "id": text_id,
        "title": request.title,
        "content": request.content,
        "category": request.category,
        "file_type": "text"
    }

    existing_data = []

    if os.path.exists(TEXT_FILE):
        with open(TEXT_FILE, "r", encoding="utf-8") as file:
            existing_data = json.load(file)

    existing_data.append(record)

    with open(TEXT_FILE, "w", encoding="utf-8") as file:
        json.dump(existing_data, file, indent=4)

    return {
        "message": "Text uploaded successfully",
        "text_id": text_id
    }


@router.post("/image")
async def upload_image(file: UploadFile = File(...)):
    image_id = str(uuid.uuid4())
    file_extension = file.filename.split(".")[-1]
    saved_name = f"{image_id}.{file_extension}"
    saved_path = os.path.join(IMAGE_DIR, saved_name)

    with open(saved_path, "wb") as image_file:
        image_file.write(await file.read())

    return {
        "message": "Image uploaded successfully",
        "image_id": image_id,
        "file_name": saved_name,
        "path": saved_path
    }