def flatten(items):
    if not isinstance(items, list):
        raise TypeError("Нужно передать список")
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result