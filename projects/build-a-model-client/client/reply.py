def text_of(reply):
    content = reply.get('content', [])
    s = ""
    for c in content:
        if c['type'] == 'text':
            s += c['text']
    return s


def is_cut_off(reply):
    return reply.get('stop_reason') == 'max_tokens'


def usage_of(reply):
    usage = reply.get('usage', {})
    itokens = usage.get('input_tokens', 0)
    otokens = usage.get('output_tokens', 0)
    return itokens, otokens


def ask(model, messages, system=None, max_tokens=300):
    return model.chat(messages, system=system, max_tokens=max_tokens)


CONTINUE = "Continue exactly where you stopped. Repeat nothing."


def ask_whole(call, messages, max_continues=2):
    reply = call(messages)
    chunk = text_of(reply)
    full_text = chunk

    for _ in range(max_continues):
        if not is_cut_off(reply):
            break
        messages = messages + [assistant_message(chunk), user_message(CONTINUE)]
        reply = call(messages)
        chunk = text_of(reply)
        full_text += chunk

    return full_text, not is_cut_off(reply)
