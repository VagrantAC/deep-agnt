def code_of(text: str):
    tokens = text.split()
    tokens.reverse()
    for token in tokens:
        if token.startswith("Q-"):
            return token.strip(".,;")
    return None


def route(model, system, messages):
    reply = model.chat(messages, system=system)
    text = "".join(
        block["text"] for block in reply["content"] if block["type"] == "text"
    )
    return code_of(text), reply["usage"]["input_tokens"]
