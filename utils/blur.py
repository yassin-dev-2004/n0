def blur_value(value):
    if isinstance(value, str):
        if len(value) <= 4:
            return "****"
        return value[:2] + "****" + value[-2:]
    return "****"


def blur_data(data):
    if isinstance(data, dict):
        return {k: blur_data(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [blur_data(v) for v in data]
    elif isinstance(data, str):
        return blur_value(data)
    return data