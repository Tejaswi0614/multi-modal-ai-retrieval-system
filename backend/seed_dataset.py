import json
import os
from PIL import Image, ImageDraw, ImageFont

DATASET_DIR = "app/dataset"
IMAGE_DIR = "app/dataset/images"
DOCUMENT_FILE = "app/dataset/documents.json"


def create_folder_structure():
    os.makedirs(DATASET_DIR, exist_ok=True)
    os.makedirs(IMAGE_DIR, exist_ok=True)


def save_documents():
    documents = [
        {
            "id": "doc_001",
            "title": "Fraud Detection Report",
            "content": "This document explains suspicious financial transactions, unusual spending behavior, anomaly detection, chargeback risk, fraud scoring, and account takeover detection using machine learning models.",
            "category": "finance",
            "file_type": "text",
            "source": "preloaded_dataset"
        },
        {
            "id": "doc_002",
            "title": "Medical Scan Summary",
            "content": "This document describes chest X-ray image analysis, abnormal lung findings, patient scan review, medical image classification, diagnostic support, and AI-assisted healthcare screening.",
            "category": "healthcare",
            "file_type": "text",
            "source": "preloaded_dataset"
        },
        {
            "id": "doc_003",
            "title": "E-Commerce Product Catalog",
            "content": "This catalog contains product images, running shoes, sports footwear, red cars, fashion items, electronics, bags, furniture, and visual search recommendations for online shopping.",
            "category": "ecommerce",
            "file_type": "text",
            "source": "preloaded_dataset"
        },
        {
            "id": "doc_004",
            "title": "Insurance Claim Image Report",
            "content": "This report contains vehicle damage inspection notes, accident claim images, repair estimation, policy verification, and claim approval recommendations.",
            "category": "insurance",
            "file_type": "text",
            "source": "preloaded_dataset"
        },
        {
            "id": "doc_005",
            "title": "Retail Visual Search Notes",
            "content": "This document explains how customers can search for similar products using images, product descriptions, color, category, and visual similarity matching.",
            "category": "retail",
            "file_type": "text",
            "source": "preloaded_dataset"
        }
    ]

    with open(DOCUMENT_FILE, "w", encoding="utf-8") as file:
        json.dump(documents, file, indent=4)

    print("Text dataset created:", DOCUMENT_FILE)


def create_sample_image(file_name, title, subtitle, background, accent):
    width = 900
    height = 600

    image = Image.new("RGB", (width, height), background)
    draw = ImageDraw.Draw(image)

    draw.rounded_rectangle(
        (60, 60, width - 60, height - 60),
        radius=35,
        outline=accent,
        width=8
    )

    draw.rectangle((0, height - 130, width, height), fill=accent)

    try:
        title_font = ImageFont.truetype("arial.ttf", 58)
        subtitle_font = ImageFont.truetype("arial.ttf", 34)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()

    draw.text((95, 190), title, fill="white", font=title_font)
    draw.text((95, 285), subtitle, fill="white", font=subtitle_font)
    draw.text((95, height - 95), "Preloaded Dataset Image", fill="white", font=subtitle_font)

    image_path = os.path.join(IMAGE_DIR, file_name)
    image.save(image_path)

    print("Image created:", image_path)


def save_images():
    images = [
        {
            "file_name": "red_car.jpg",
            "title": "Red Car",
            "subtitle": "Vehicle image for visual retrieval",
            "background": (127, 29, 29),
            "accent": (239, 68, 68)
        },
        {
            "file_name": "sports_shoes.jpg",
            "title": "Sports Shoes",
            "subtitle": "Product image for e-commerce search",
            "background": (30, 64, 175),
            "accent": (59, 130, 246)
        },
        {
            "file_name": "xray_scan.jpg",
            "title": "X-Ray Scan",
            "subtitle": "Medical image for scan retrieval",
            "background": (31, 41, 55),
            "accent": (148, 163, 184)
        },
        {
            "file_name": "vehicle_damage.jpg",
            "title": "Vehicle Damage",
            "subtitle": "Insurance claim image sample",
            "background": (120, 53, 15),
            "accent": (245, 158, 11)
        },
        {
            "file_name": "product_bag.jpg",
            "title": "Product Bag",
            "subtitle": "Retail catalog visual item",
            "background": (88, 28, 135),
            "accent": (168, 85, 247)
        }
    ]

    for item in images:
        create_sample_image(
            item["file_name"],
            item["title"],
            item["subtitle"],
            item["background"],
            item["accent"]
        )


def main():
    create_folder_structure()
    save_documents()
    save_images()
    print("Preloaded dataset setup completed successfully.")


if __name__ == "__main__":
    main()