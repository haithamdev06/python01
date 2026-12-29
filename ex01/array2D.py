def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape of a 2D list, slice it, and print the new shape."""
    if (
        not isinstance(family, list)
        or not isinstance(start, int)
        or not isinstance(end, int)
        or isinstance(start, bool)
        or isinstance(end, bool)
    ):
        raise TypeError("Invalid input types.")

    if len(family) == 0 or not all(isinstance(row, list) for row in family):
        raise ValueError("Family must be a non-empty 2D list.")

    row_len = len(family[0])
    if not all(len(row) == row_len for row in family):
        raise ValueError("All rows in family must have the same size.")

    print(f"My shape is : ({len(family)}, {row_len})")
    sliced = family[start:end]
    new_cols = len(sliced[0]) if sliced else 0
    print(f"My new shape is : ({len(sliced)}, {new_cols})")
    return sliced
