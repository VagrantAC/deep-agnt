def code_of(text: str):
    tokens = text.split()
    tokens.reverse()
    for token in tokens:
        if token.startswith("Q-"):
            return token.strip(".,;")
    return None
