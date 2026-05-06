def first_item(items):
    if not items:
        raise ValueError("Cannot get first item of empty list")
    return items[0]
