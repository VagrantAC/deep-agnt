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
