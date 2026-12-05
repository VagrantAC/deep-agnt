def bm25_term(tf, length, average, weight, k1=K1, b=B):
    return weight * tf * (k1 + 1) / (tf + k1 * (1 - b + b * length / average))


def bm25_scores(query, index, weights, by_id, average):
    scores = {}
    for token in tokenize(query):
        if token not in index:
            continue
        weight = weights[token]
        for doc_id, tf in index[token].items():
            length = by_id[doc_id]
            scores[doc_id] = scores.get(doc_id, 0) + bm25_term(tf, length, average, weight)
    
    return scores


def bm25_rank(query, index, weights, by_id, average):
    scores = bm25_scores(query, index, weights, by_id, average)

    def sort_key(doc_id):
        s = scores.get(doc_id)
        if s is None:
            return (1, 0.0, int(doc_id))
        return (0, -s, int(doc_id))

    return sorted(by_id, key=sort_key)
