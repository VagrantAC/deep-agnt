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
