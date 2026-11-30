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
