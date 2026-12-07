def check_even(num):
    if not isinstance(num, int):
        raise TypeError("Input must be an integer.")
    if num == 0:
        return "Even"
    elif num % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Test cases
print(check_even(4))    # Expected: "Even"
print(check_even(5))    # Expected: "Odd"
print(check_even(0))    # Expected: "Even"
print(check_even(-4))   # Expected: "Even"
print(check_even(-5))   # Expected: "Odd"