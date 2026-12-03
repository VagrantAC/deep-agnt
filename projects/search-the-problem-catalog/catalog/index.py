import re

def tokenize(text: str) -> list[str]:
    return re.findall(r'[a-z0-9]+', text.lower())


def doc_text(doc):
    return f"{doc['title']} {doc['title']} {doc['category']} {', '.join(doc['skills'])} {doc['text']}"


def postings(docs):
    index = {}
    for doc in docs:
        doc_id = doc["id"]
        tokens = tokenize(doc_text(doc))
        for tok in tokens:
            if tok not in index:
                index[tok] = {}
            index[tok][doc_id] = index[tok].get(doc_id, 0) + 1
    return index


def lengths(docs):
    index = postings(docs)
    by_id = {}
    for token, doc_counts in index.items():
        for doc_id, count in doc_counts.items():
            by_id[doc_id] = by_id.get(doc_id, 0) + count

    if not by_id:
        return {}, 0.0

    average = sum(by_id.values()) / len(by_id)
    return by_id, average


import math

def idf(index, n):
    result = {}
    for token, doc_counts in index.items():
        df = len(doc_counts)
        result[token] = math.log(1 + (n - df + 0.5) / (df + 0.5))
    return result
