import random
import string
from datetime import datetime
import math


def generate_secure_password(length):
    """
    Generates a random password of a specified length that always includes
    at least one uppercase letter, one lowercase letter, and one digit.

    Parameters:
        length (int): Desired password length (must be greater than 8).

    Returns:
        str: Randomly generated password containing uppercase letters,
             lowercase letters, and digits.

    Raises:
        ValueError: If length is not an integer greater than 8.
    """
    if not isinstance(length, int) or length <= 8:
        raise ValueError("Password length must be an integer greater than 8.")

    # Ensure at least one uppercase, one lowercase, and one digit
    password_chars = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits)
    ]

    # Fill the rest of the password with random characters
    all_chars = string.ascii_uppercase + string.ascii_lowercase + string.digits
    remaining_length = length - 3
    password_chars += [random.choice(all_chars) for _ in range(remaining_length)]

    # Shuffle the characters to randomize their positions
    random.shuffle(password_chars)

    # Convert list of characters to string
    password = ''.join(password_chars)
    return password


def calculate_days_between(date1_str, date2_str):
    """
    Calculates the difference in days between two dates.

    Parameters:
        date1_str (str): First date in 'YYYY-MM-DD' format.
        date2_str (str): Second date in 'YYYY-MM-DD' format.

    Returns:
        int: Absolute difference in days between the two dates.

    Raises:
        ValueError: If the date format is incorrect.
    """
    try:
        date1 = datetime.strptime(date1_str, "%Y-%m-%d")
        date2 = datetime.strptime(date2_str, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Dates must be in 'YYYY-MM-DD' format.")

    difference = abs((date2 - date1).days)
    return difference


def calculate_circle_area(radius):
    """
    Calculates the area of a circle.

    Parameters:
        radius (float or int): Radius of the circle.

    Returns:
        float: Area of the circle.

    Raises:
        ValueError: If radius is not positive.
    """
    if radius <= 0:
        raise ValueError("Radius must be a positive number.")

    area = math.pi * radius ** 2
    return area


# ---------------- Interactive Prompts ----------------

# 1️⃣ Generate a password
try:
    length = int(input("Enter desired password length (must be > 8): "))
    password = generate_secure_password(length)
    print("Generated Password:", password)
except ValueError as e:
    print("Error:", e)

print("\n----------------------------------\n")

# 2️⃣ Calculate days between two dates
try:
    date1 = input("Enter the first date (YYYY-MM-DD): ")
    date2 = input("Enter the second date (YYYY-MM-DD): ")
    days_difference = calculate_days_between(date1, date2)
    print(f"Number of days between {date1} and {date2}: {days_difference}")
except ValueError as e:
    print("Error:", e)

print("\n----------------------------------\n")

# 3️⃣ Calculate circle area
try:
    radius = float(input("Enter the radius of the circle: "))
    area = calculate_circle_area(radius)
    print(f"Area of the circle with radius {radius}: {area:.2f}")
except ValueError as e:
    print("Error:", e)
