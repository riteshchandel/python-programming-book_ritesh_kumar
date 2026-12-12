def remove_duplicates_in_place(items):
    """Remove repeated values from a list, keeping first occurrences.

    The supplied list is modified directly and the function returns
    None. The elements must be hashable.
    """
    seen = set()
    unique_items = []
    for item in items:
        if item not in seen:
            seen.add(item)
            unique_items.append(item)
    items[:] = unique_items

cities = ["Delhi", "Pune", "Delhi", "Agra", "Pune"]
result = remove_duplicates_in_place(cities)
print(cities)
print(result)
