import json
import os
import shutil
from torchvision.datasets import CIFAR10
from PIL import Image

DATASET_DIR = "app/dataset"
IMAGE_DIR = "app/dataset/images"
DOCUMENT_FILE = "app/dataset/documents.json"
RAW_DATA_DIR = "raw_datasets"

LABELS = {
    0: "airplane",
    1: "car",
    2: "bird",
    3: "cat",
    4: "deer",
    5: "dog",
    6: "frog",
    7: "horse",
    8: "ship",
    9: "truck",
}


def create_folders():
    os.makedirs(DATASET_DIR, exist_ok=True)
    os.makedirs(IMAGE_DIR, exist_ok=True)
    os.makedirs(RAW_DATA_DIR, exist_ok=True)


def clear_old_images():
    if os.path.exists(IMAGE_DIR):
        shutil.rmtree(IMAGE_DIR)

    os.makedirs(IMAGE_DIR, exist_ok=True)


def save_documents():
    documents = [
        {
            "id": "doc_001",
            "title": "Vehicle Search Dataset",
            "content": "This dataset contains car, truck, ship, and airplane images for visual retrieval and transportation search.",
            "category": "vehicle",
            "file_type": "text",
            "source": "preloaded_dataset"
        },
        {
            "id": "doc_002",
            "title": "Animal Image Dataset",
            "content": "This dataset contains cat, dog, horse, deer, bird, and frog images for animal-related visual search.",
            "category": "animals",
            "file_type": "text",
            "source": "preloaded_dataset"
        },
        {
            "id": "doc_003",
            "title": "Multi-Class Image Retrieval Dataset",
            "content": "This dataset supports image search across multiple categories including vehicles, animals, birds, ships, and airplanes.",
            "category": "image_search",
            "file_type": "text",
            "source": "preloaded_dataset"
        },
        {
            "id": "doc_004",
            "title": "AI Visual Search System",
            "content": "This document explains semantic image retrieval using CLIP embeddings, FAISS vector search, and natural language queries.",
            "category": "ai_search",
            "file_type": "text",
            "source": "preloaded_dataset"
        }
    ]

    with open(DOCUMENT_FILE, "w", encoding="utf-8") as file:
        json.dump(documents, file, indent=4)

    print("Text documents created:", DOCUMENT_FILE)


def save_cifar_images(limit=1000):
    dataset = CIFAR10(
        root=RAW_DATA_DIR,
        train=True,
        download=True
    )

    class_counts = {name: 0 for name in LABELS.values()}
    saved_count = 0

    for image, label in dataset:
        if saved_count >= limit:
            break

        category = LABELS[label]
        class_counts[category] += 1

        file_name = f"{category}_{class_counts[category]:04d}.jpg"
        image_path = os.path.join(IMAGE_DIR, file_name)

        image = image.resize((512, 512), Image.Resampling.LANCZOS)
        image.save(image_path, "JPEG", quality=95)

        saved_count += 1

    print(f"{saved_count} images saved inside:", IMAGE_DIR)
    print("Image categories:", class_counts)


def main():
    create_folders()
    clear_old_images()
    save_documents()
    save_cifar_images(limit=1000)
    print("Large preloaded image dataset created successfully.")


if __name__ == "__main__":
    main()