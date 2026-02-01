def personalinfo(**kwargs):
    result = []
    for key, value in kwargs.items():
        result.append(f"{key}:{value}")
    return ", ".join(result)
