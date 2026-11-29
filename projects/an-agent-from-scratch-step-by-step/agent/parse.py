def text_blocks(response):
    blocks = []
    contents = response.get('content')
    if contents is None:
        return []
    for content in contents:
        if content.get('type') == 'text':
            blocks.append(content['text'])
    return blocks
