import faiss
import numpy as np
import os
import pickle

TEXT_INDEX_PATH = "app/storage/text_index.faiss"
TEXT_META_PATH = "app/storage/text_metadata.pkl"

IMAGE_INDEX_PATH = "app/storage/image_index.faiss"
IMAGE_META_PATH = "app/storage/image_metadata.pkl"


def save_index(index, metadata, index_path, meta_path):
    faiss.write_index(index, index_path)

    with open(meta_path, "wb") as file:
        pickle.dump(metadata, file)


def load_index(index_path, meta_path):
    if not os.path.exists(index_path) or not os.path.exists(meta_path):
        return None, []

    index = faiss.read_index(index_path)

    with open(meta_path, "rb") as file:
        metadata = pickle.load(file)

    return index, metadata


def build_faiss_index(vectors):
    vectors = np.array(vectors).astype("float32")
    dimension = vectors.shape[1]

    index = faiss.IndexFlatIP(dimension)
    index.add(vectors)

    return index


def search_index(query_vector, index, metadata, top_k):
    query_vector = np.array([query_vector]).astype("float32")
    scores, positions = index.search(query_vector, top_k)

    results = []

    for score, position in zip(scores[0], positions[0]):
        if position == -1:
            continue

        item = metadata[position]
        item["semantic_score"] = round(float(score), 4)
        results.append(item)

    return results