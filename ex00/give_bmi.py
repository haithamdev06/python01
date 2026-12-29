def give_bmi(
    height: list[int | float], weight: list[int | float]
) -> list[int | float]:
    """Function that returns a list of calculated bmi"""
    if len(height) != len(weight):
        raise ValueError("Height and weight lists must have the same length.")
    bmi = []
    for h, w in zip(height, weight):
        if not isinstance(h, (int, float)) or not isinstance(w, (int, float)):
            raise TypeError("Elements must be integers or floats.")
        if h <= 0 or w <= 0:
            raise ValueError("Height and weight must be greater than zero.")
        bmi.append(w / (h ** 2))
    return bmi


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return a list of booleans indicating if each BMI exceeds the limit."""
    if not isinstance(bmi, list) or not isinstance(limit, int):
        raise TypeError("Invalid input types.")

    flag = []
    for i in bmi:
        if not isinstance(i, (int, float)) or isinstance(i, bool):
            raise TypeError("BMI elements must be integers or floats.")
        flag.append(i > limit)
    return flag
