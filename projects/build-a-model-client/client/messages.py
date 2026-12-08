def user_message(text):
    return {
        "role": 'user',
        "content": text,
    }


def assistant_message(text):
    return {
        "role": 'assistant',
        'content': text,
    }
