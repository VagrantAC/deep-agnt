DELIMITERS = ",;|@()-."
_TABLE = str.maketrans(DELIMITERS, " " * len(DELIMITERS))


def tokenize(text: str) -> list[str]:
    return text.lower().translate(_TABLE).split()


def doc_text(doc):
    return f"{doc['title']} {doc['title']} {doc['category']} {', '.join(doc['skills'])} {doc['text']}"
