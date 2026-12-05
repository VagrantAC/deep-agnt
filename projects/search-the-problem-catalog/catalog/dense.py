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
