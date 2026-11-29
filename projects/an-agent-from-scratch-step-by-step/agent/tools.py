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
