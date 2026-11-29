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
