def param_schema(kind, description):
    return {
        'type': kind,
        'description': description
    }


def required_params(params):
    keys = []
    for key in params.keys():
        param = params[key]
        if param[2]:
            keys.append(key)
    return keys


def tool_spec(name, description, params):
    required = required_params(params)
    properties = {}
    for key in params.keys():
        param = params[key]
        properties[key] = param_schema(param[0], param[1])

    return {
        'name': name,
        'description': description,
        'input_schema': {
            'type': 'object',
            'properties': properties,
            'required': required,
        }
    }


def tool_result(tool_use_id, content, is_error=False):
    result = {
        'type': 'tool_result',
        'tool_use_id': tool_use_id,
        'content': str(content),
    }
    if is_error:
        result['is_error'] = is_error
    return result


def run_tool(block, registry):
    func = registry.get(block['name'])
    if func is None:
        return tool_result(block['id'], "unknown tool '{}'".format(block['name']), True)
    try:
        return tool_result(block['id'], func(**block['input']))
    except Exception as e:
        return tool_result(block['id'], "{}: {}".format(type(e).__name__, e), True)
