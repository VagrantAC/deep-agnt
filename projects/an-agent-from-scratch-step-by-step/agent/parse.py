def text_blocks(response):
    blocks = []
    contents = response.get('content')
    if contents is None:
        return []
    for content in contents:
        if content.get('type') == 'text':
            blocks.append(content['text'])
    return blocks


def text_of(response):
    blocks = text_blocks(response)
    new_blocks = []
    for block in blocks:
        new_blocks.append(block.strip())
    return '\n'.join(new_blocks)


def tool_uses(response):
    content = response.get('content')
    if content is None:
        return []
    resp = []
    for c in content:
        if c['type'] == 'tool_use':
            resp.append(c)
    return resp


def wants_tool(response):
    stop_reason = response.get('stop_reason')
    if stop_reason is not None and stop_reason == 'tool_use':
        return True
    return False


def assistant_message(response):
    content = response.get('content')
    content = [] if content is None else content
    return {
        'role': 'assistant',
        'content': content
    }
