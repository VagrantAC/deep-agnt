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


def measure(model, build, tickets):
    if len(tickets) == 0:
        return {"accuracy": 0.0, "tokens": 0}

    right = 0
    total_tokens = 0
    for ticket, code in tickets:
        system, messages = build(ticket)
        got, token = route(model, system, messages)
        if code == got:
            right += 1
        total_tokens += token

    return {
        "accuracy": round(right / len(tickets), 3),
        "tokens": round(total_tokens / len(tickets)),
    }
