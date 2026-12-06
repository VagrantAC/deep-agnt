def build_engine(embedder, docs):
    by_id = {doc["id"]: doc for doc in docs}
    index = postings(docs)
    length_by_id, average = lengths(docs)
    weights = idf(index, len(docs))
    vectors = embed_catalog(embedder, docs)
    return {
        "docs": docs,
        "by_id": by_id,
        "index": index,
        "weights": weights,
        "lengths": length_by_id,
        "average": average,
        "vectors": vectors,
    }


def explain(results):
    s = ""
    for result in results:
        title = result.get("title")
        bm25 = result.get("bm25")
        dense = result.get("dense")
        fused = result.get("fused")
        final = result.get("final")
        s += f"{final}. {title} (bm25 {bm25}, dense {dense}, fused {fused})\n"
    return s if len(s) != 0 else "no results"
