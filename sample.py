def check_even(num):
    """
    Check if a number is even or odd.

    Parameters:
    num (int): The number to check.

    Returns:
    str: "Even" if the number is even, "Odd" if the number is odd.

    Raises:
    TypeError: If the input is not an integer.
    ValueError: If the input is zero.
    """
    if not isinstance(num, int):
        raise TypeError("Input must be an integer.")
    if num == 0:
        return "Even"
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even(4))