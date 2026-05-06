def first_item(items):
    if not items:
        raise ValueError("Cannot get first item from empty list")
    return items[0]
