def format_user_info(**kwargs):
    result = []
    for key, value in kwargs.items():
        result.append(f"{key}: {value}")
    return ", ".join(result)
