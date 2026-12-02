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
