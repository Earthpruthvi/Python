
"""
Exercise 1: Basic Functions in Python

Description:
This program demonstrates how to define and call a function.
The function accepts a user's name and displays a greeting message.
"""

def greet_user(name):
    """
    Display a greeting message for the given user.

    Args:
        name (str): The name of the user.

    Returns:
        None: This function only displays messages.
    """

    print(f"Hello, {name}!")
    print("Welcome to Python Functions.")


# Calling the function with different arguments
greet_user("Pruthvi")
greet_user("Earth")
