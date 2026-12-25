
# helpers.py

import secrets
import string


def convert_temperature(value, unit):
    """Convert Celsius to Fahrenheit or Fahrenheit to Celsius."""
    if unit.upper() == "C":
        return (value * 9/5) + 32
    elif unit.upper() == "F":
        return (value - 32) * 5/9
    else:
        raise ValueError("Please enter C or F.")


def analyze_text(text):
    """Count words, characters, and sentences in a text."""
    words = len(text.split())
    characters = len(text)
    sentences = sum(text.count(mark) for mark in ".!?")

    return words, characters, sentences


def calculate_tip(bill, tip_percent, people):
    """Calculate tip amount and total amount per person."""
    if bill < 0 or tip_percent < 0 or people <= 0:
        raise ValueError("Please enter valid positive values.")

    tip = bill * tip_percent / 100
    total = bill + tip
    per_person = total / people

    return tip, total, per_person


def generate_password(length=12):
    """Generate a random password containing letters, digits, and symbols."""
    if length < 8:
        raise ValueError("Password length must be at least 8.")

    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice("!@#$%^&*")
    ]

    for _ in range(length - 4):
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)

    return "".join(password)
