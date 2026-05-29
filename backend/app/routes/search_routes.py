import time
from fastapi import APIRouter

from app.models.schemas import SearchRequest
from app.services.embedding_service import get_text_embedding, get_clip_text_embedding
from app.services.faiss_service import (
    load_index,
    search_index,
    TEXT_INDEX_PATH,
    TEXT_META_PATH,
    IMAGE_INDEX_PATH,
    IMAGE_META_PATH
)
from app.services.bm25_service import rerank_with_bm25

router = APIRouter()


@router.post("/text")
def search_text(request: SearchRequest):
    start_time = time.time()

    index, metadata = load_index(TEXT_INDEX_PATH, TEXT_META_PATH)

    if index is None:
        return {
            "message": "Text index not found. Please run /index/build first.",
            "results": []
        }

    query_vector = get_text_embedding(request.query)
    semantic_results = search_index(query_vector, index, metadata, request.top_k * 3)
    ranked_results = rerank_with_bm25(request.query, semantic_results)

    latency = round((time.time() - start_time) * 1000, 2)

    return {
        "query": request.query,
        "search_type": "semantic_text_search",
        "latency_ms": latency,
        "total_results": len(ranked_results[:request.top_k]),
        "results": ranked_results[:request.top_k]
    }


@router.post("/image")
def search_image(request: SearchRequest):
    start_time = time.time()

    index, metadata = load_index(IMAGE_INDEX_PATH, IMAGE_META_PATH)

    if index is None:
        return {
            "message": "Image index not found. Please upload images and run /index/build first.",
            "results": []
        }

    query_vector = get_clip_text_embedding(request.query)
    results = search_index(query_vector, index, metadata, request.top_k)

    latency = round((time.time() - start_time) * 1000, 2)

    return {
        "query": request.query,
        "search_type": "text_to_image_clip_search",
        "latency_ms": latency,
        "total_results": len(results),
        "results": results
    }


@router.post("/hybrid")
def hybrid_search(request: SearchRequest):
    start_time = time.time()

    text_index, text_metadata = load_index(TEXT_INDEX_PATH, TEXT_META_PATH)
    image_index, image_metadata = load_index(IMAGE_INDEX_PATH, IMAGE_META_PATH)

    combined_results = []

    if text_index is not None:
        text_vector = get_text_embedding(request.query)
        text_results = search_index(text_vector, text_index, text_metadata, request.top_k)
        combined_results.extend(text_results)

    if image_index is not None:
        image_vector = get_clip_text_embedding(request.query)
        image_results = search_index(image_vector, image_index, image_metadata, request.top_k)
        combined_results.extend(image_results)

    ranked_results = sorted(
        combined_results,
        key=lambda item: item.get("semantic_score", 0),
        reverse=True
    )

    latency = round((time.time() - start_time) * 1000, 2)

    return {
        "query": request.query,
        "search_type": "hybrid_text_image_search",
        "latency_ms": latency,
        "total_results": len(ranked_results[:request.top_k]),
        "results": ranked_results[:request.top_k]
    }