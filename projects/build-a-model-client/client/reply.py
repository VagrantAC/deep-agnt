def text_of(reply):
    content = reply.get('content', [])
    s = ""
    for c in content:
        if c['type'] == 'text':
            s += c['text']
    return s
