def first_call(llm, question, system, max_tokens=100):
    """Ask one question. Return the text, the stop reason and the token counts."""
    resp = llm.messages.create(
        system=system,
        messages=[{"role": "user", "content": question}],
        max_tokens=max_tokens,
    )
    return {
        "text": resp.text.strip(),
        "stop_reason": resp.stop_reason,
        "input_tokens": resp.usage.input_tokens,
        "output_tokens": resp.usage.output_tokens,
    }
