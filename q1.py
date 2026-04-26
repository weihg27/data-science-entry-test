
def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """

    # Check if both are numeric (int or float, excluding bool)
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1

    # Swap using only x and y
    x = x + y
    y = x - y
    x = x - y

    print("Swapped values:")
    print("x =", x)
    print("y =", y)


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

result1 = swap("Apple", 10)
print("Return value:", result1)

print()  # spacer

result2 = swap(9, 17)
print("Return value:", result2)


