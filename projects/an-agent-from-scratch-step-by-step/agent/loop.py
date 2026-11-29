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


def run_agent(task, model, tools, specs, max_turns=6):
    messages = [user_message(task)]
    for turn in range(max_turns):
        reply = model.chat(messages, tools=specs)
        if wants_tool(reply):
            handle_tool_turn(reply, messages, tools)
        else:
            return text_of(reply)
    return None
