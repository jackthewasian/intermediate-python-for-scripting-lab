import math

def validate_age(age):
    """
    Validates that the provided age is a positive integer.

    Parameters:
        age (int): The age to validate.

    Returns:
        int: The validated age if it is a positive integer.

    Raises:
        ValueError: If the age is not an integer or is less than or equal to 0.

    Note:
        This function should be called inside a try/except block
        to properly handle potential ValueError exceptions.
    """
    if not isinstance(age, int) or age <= 0:
        raise ValueError("Age must be a positive integer.")
    return age


def calculate_rectangle_area(length, width):
    """Returns the area of a rectangle."""
    return length * width


def calculate_circle_area(radius):
    """Returns the area of a circle."""
    return math.pi * radius ** 2


def get_area(shape, *args):
    """
    Determines the area of a given shape ("rectangle" or "circle")
    and calls the appropriate area function.
    """
    shape = shape.lower()

    if shape == "rectangle":
        if len(args) != 2:
            raise ValueError("Rectangle requires length and width.")
        return calculate_rectangle_area(args[0], args[1])

    elif shape == "circle":
        if len(args) != 1:
            raise ValueError("Circle requires radius.")
        return calculate_circle_area(args[0])

    else:
        raise ValueError("Unsupported shape. Choose 'rectangle' or 'circle'.")


# ----------- User Interaction Section -----------

# Age validation with user input
try:
    user_age = int(input("Enter your age: "))
    valid_age = validate_age(user_age)
    print(f"Validated age: {valid_age}")
except ValueError as e:
    print(f"Error: {e}")

print("\nArea Calculator")

# Shape selection
shape_choice = input("Enter shape (rectangle/circle): ").lower()

try:
    if shape_choice == "rectangle":
        length = float(input("Enter the length: "))
        width = float(input("Enter the width: "))
        area = get_area("rectangle", length, width)

    elif shape_choice == "circle":
        radius = float(input("Enter the radius: "))
        area = get_area("circle", radius)

    else:
        raise ValueError("Invalid shape selected.")

    print(f"The area of the {shape_choice} is {area:.2f}")

except ValueError as e:
    print(f"Error: {e}")
