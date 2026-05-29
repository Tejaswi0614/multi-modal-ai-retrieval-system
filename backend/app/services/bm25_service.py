from rank_bm25 import BM25Okapi


def tokenize(text):
    return text.lower().split()


def rerank_with_bm25(query, results):
    if not results:
        return []

    documents = [item.get("content", "") for item in results]
    tokenized_documents = [tokenize(doc) for doc in documents]

    bm25 = BM25Okapi(tokenized_documents)
    bm25_scores = bm25.get_scores(tokenize(query))

    ranked_results = []

    for item, bm25_score in zip(results, bm25_scores):
        semantic_score = item.get("semantic_score", 0)

        final_score = (0.7 * semantic_score) + (0.3 * float(bm25_score))

        item["bm25_score"] = round(float(bm25_score), 4)
        item["final_score"] = round(final_score, 4)

        ranked_results.append(item)

    ranked_results.sort(key=lambda x: x["final_score"], reverse=True)
    return ranked_results