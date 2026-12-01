DELIMITERS = ",;|@()-"
_TABLE = str.maketrans(DELIMITERS, " " * len(DELIMITERS))


def tokenize(text: str) -> list[str]:
    return text.lower().translate(_TABLE).split()
