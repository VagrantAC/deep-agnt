def rrf(rankings, k=RRF_K):
    ties = {}
    for ranking in rankings:
        for i in range(len(ranking)):
            key = ranking[i]
            if ties.get(key) is None:
                ties[key] = 0
            ties[key] += 1 / (k + i + 1)
    
    keys = ties.keys()
    return sorted(keys, key=lambda key: (-ties[key]))
