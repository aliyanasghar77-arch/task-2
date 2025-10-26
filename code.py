# sonar_demo.py
# Purpose: Simple script with small duplication, 1 insecure part, and mostly reliable logic.

import subprocess

# ------------------- Utility Functions -------------------

def greet_user(name):
    """Return a greeting message."""
    return f"Hello, {name}!"

def safe_divide(a, b):
    """Perform safe division with error handling."""
    try:
        return a / b
    except ZeroDivisionError:
        return None

# --- Duplicated Logic (intentional small duplication ~10%) ---
def format_output(value):
    if value is None:
        return "No result"
    return f"Result: {value}"

def format_result(value):  # duplicated logic
    if value is None:
        return "No result"
    return f"Result: {value}"

# ------------------- Core Operations -------------------

def calculate_sum(numbers):
    """Return the sum of all numbers in a list."""
    total = 0
    for n in numbers:
        total += n
    return total

def calculate_average(numbers):
    """Return the average using safe_divide."""
    total = calculate_sum(numbers)
    return safe_divide(total, len(numbers))

def show_summary(numbers):
    """Display sum and average results."""
    total = calculate_sum(numbers)
    avg = calculate_average(numbers)
    print(format_output(total))
    print(format_result(avg))

# ------------------- Insecure Function (intentional 5%) -------------------
def run_insecure_command(cmd):
    """
    ❌ Intentionally insecure function (for SonarQube demo)
    Sonar will flag this because of shell=True risk.
    DO NOT use this in production.
    """
    subprocess.call(cmd, shell=True)  # <--- security issue (intentional)

# ------------------- Main Execution -------------------
if __name__ == "__main__":
    nums = [2, 4, 6, 8]
    show_summary(nums)

    name = input("Enter your name: ")
    print(greet_user(name))

    # Insecure example usage (to trigger Sonar warning)
    # run_insecure_command("echo Hello")  # Uncomment to test in Sonar
