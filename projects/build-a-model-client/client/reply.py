def text_of(reply):
    content = reply.get('content', [])
    s = ""
    for c in content:
        if c['type'] == 'text':
            s += c['text']
    return s


def is_cut_off(reply):
    return reply.get('stop_reason') == 'max_tokens'
