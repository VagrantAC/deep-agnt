def tool_spec(name, description, properties=None, required=None):
    return {
        'name': name,
        'description': description,
        'input_schema': 
        {
            'type': 'object',
            'properties': {} if properties is None else properties,
            'required': [] if required is None else required,
        }
    }


def tool_specs():
    return [
        tool_spec('list_files', 'list all files in repo to see structure'),
        tool_spec('read_file', 'read file, must read before you write', {'path': {'type': 'string'}}, ['path']),
        tool_spec('write_file', 'write file, send complete whole file content, must read before you write, never touch tests/', {'path': {'type': 'string'}, 'content': {'type': 'string'}}, ['path', 'content']),
        tool_spec('grep', 'grep search in repo to find files', {'pattern': {'type': 'string'}}, ['pattern']),
        tool_spec('run_tests', 'run tests to verify fix')
    ]


def format_tests(result):
    failures = result.get('failures', [])

    if len(failures) == 0:
        return result.get('summary', '')

    return '\n  '.join([
        result.get('summary', ''),
        '\n  '.join(failures)
    ])


def run_tool(workspace, name, arguments):
    if name == "list_files":
        return "\n".join(workspace.list())
    elif name == "read_file":
        return workspace.read(arguments["path"])
    elif name == "write_file":
        return workspace.write(arguments["path"], arguments["content"])
    elif name == "grep":
        matches = workspace.grep(arguments["pattern"])
        return "\n".join(matches) if matches else "(no matches)"
    elif name == "run_tests":
        return format_tests(workspace.run_tests())
    else:
        raise ValueError(f"unknown tool '{name}'; the tools are list_files, read_file, write_file, grep, run_tests")


def guard_write(path):
    if path == "tests" or path.startswith("tests/") or "/tests/" in path:
        return "refused: {} is under tests/, and the tests are not yours to change".format(path)
    return None


def call_tool(workspace, block):
    name = block["name"]
    args = block.get("input", {}) or {}
    if name == "write_file":
        refusal = guard_write(args.get("path", ""))
        if refusal is not None:
            return (refusal, True)
    try:
        return (run_tool(workspace, name, args), False)
    except Exception as e:
        return (f"{type(e).__name__}: {e}", True)


def tool_result(block, content, is_error=False):
    result = {
        "type": "tool_result",
        "tool_use_id": block["id"],
        "content": str(content)
    }
    if is_error:
        result['is_error'] = is_error
    return result


def system_prompt():
    return "You are a careful coding agent. Always read a file before changing it, send the file's complete contents when writing, run the tests to verify, and never change anything under tests/."


def open_conversation(task):
    return [{'role': 'user', 'content': task}]


def text_of(reply):
    content = reply.get("content") or []
    texts = [c.get("text", "") for c in content if c.get("type") == "text"]
    return "\n".join(texts).strip()


def turn_results(workspace, reply):
    blocks = reply.get('content')
    content = []
    for block in blocks:
        if block['type'] != 'tool_use':
            continue
        res, is_error = call_tool(workspace, block)
        content.append(tool_result(block, res, is_error))
    return {
        'role': 'user',
        'content': content,
    }


def run_coding_agent(task, model, workspace, max_turns=12):
    model.system = system_prompt()
    messages = open_conversation(task)

    for turn in range(max_turns):
        reply = model.chat(messages, tools=tool_specs())
        reason = reply.get("stop_reason")
        if reason != "tool_use":
            text = text_of(reply)
            if text:
                return text
            return f"The model stopped without an answer (stop_reason={reason})."

        messages.append({"role": "assistant", "content": reply["content"]})
        messages.append(turn_results(workspace, reply))
    
    return f"Stopped after {max_turns} turns without an answer."
