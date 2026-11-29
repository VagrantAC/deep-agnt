def user_message(text):
    return {
        'role': 'user',
        'content': text
    }


def results_message(results):
    return {
        'role': 'user',
        'content': results
    }


def handle_tool_turn(reply, messages, tools):
    messages.append(assistant_message(reply))
    results = []
    for block in tool_uses(reply):
        results.append(run_tool(block, tools))
    messages.append(results_message(results))
    return results
