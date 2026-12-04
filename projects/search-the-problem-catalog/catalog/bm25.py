def bm25_term(tf, length, average, weight, k1=K1, b=B):
    return weight * tf * (k1 + 1) / (tf + k1 * (1 - b + b * length / average))
