def flatten(lst):
    """flatten([1, [2, [3, 4]], 5]) -> [1, 2, 3, 4, 5]
    Hint: if an item is a list, flatten it recursively."""
    l1 = []
    for x in lst:
        if not isinstance(x, list):
            l1.append(x)
        else:
            l1.extend(flatten(x))     
    return(l1)
print(flatten([1, [2, [3, [4, [5]]]]]))