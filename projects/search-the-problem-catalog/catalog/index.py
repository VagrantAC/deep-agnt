import re

def tokenize(text: str) -> list[str]:
    return re.findall(r'[a-z0-9]+', text.lower())


def doc_text(doc):
    return f"{doc['title']} {doc['title']} {doc['category']} {', '.join(doc['skills'])} {doc['text']}"
