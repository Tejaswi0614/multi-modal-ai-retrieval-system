import numpy as np
from sentence_transformers import SentenceTransformer

text_model = SentenceTransformer("all-MiniLM-L6-v2")
clip_model = SentenceTransformer("clip-ViT-B-32")


def get_text_embedding(text):
    vector = text_model.encode(text)
    return normalize_vector(vector)


def get_clip_text_embedding(text):
    vector = clip_model.encode(text)
    return normalize_vector(vector)


def get_image_embedding(image_path):
    vector = clip_model.encode(image_path)
    return normalize_vector(vector)


def normalize_vector(vector):
    vector = np.array(vector).astype("float32")
    norm = np.linalg.norm(vector)

    if norm == 0:
        return vector

    return vector / norm