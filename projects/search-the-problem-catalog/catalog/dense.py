def in_batches(items, size):
    res = []
    batch_len = int(len(items) / size) + (0 if len(items) % size == 0 else 1)
    for i in range(batch_len):
        l = i * size
        r = min((i + 1) * size, len(items))
        res.append(items[l:r])

    return res


def embed_catalog(embedder, docs):
    vectors = {}
    for batch in in_batches(docs, EMBED_BATCH):
        vecs = embedder.embed([doc_text(doc) for doc in batch])
        for doc, v in zip(batch, vecs):
            vectors[str(doc["id"])] = v
    return vectors



def dense_rank(vector, vectors):
    scores = {}
    for doc_id, v in vectors.items():
        score = sum(a * b for a, b in zip(vector, v)) / (
            math.sqrt(sum(a * a for a in vector)) * math.sqrt(sum(b * b for b in v))
        )
        scores[doc_id] = score
    sorted_docs = sorted(scores, key=lambda doc_id: (-scores[doc_id], int(doc_id)))
    return sorted_docs


def embed_queries(embedder, queries):
    vectors = []
    for docs in in_batches(queries, EMBED_BATCH):
        vecs = embedder.embed(docs)
        for vec in vecs:
            vectors.append(vec)
    return vectors
