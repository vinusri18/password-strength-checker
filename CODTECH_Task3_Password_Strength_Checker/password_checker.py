"""
CODTECH Internship - Task 3: Password Strength Checker
Checks password characteristics locally. Does not store or transmit input.
"""
import getpass
import re

COMMON_PASSWORDS = {
    "password", "password123", "123456", "123456789",
    "qwerty", "abc123", "admin", "letmein", "welcome"
}


def check_password(password: str):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters; 12 or more is better.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Consider adding a symbol.")

    if password.lower() in COMMON_PASSWORDS:
        return "Very Weak", ["This is a commonly used password. Choose a unique one."]

    if len(password) < 8:
        return "Weak", feedback

    if score >= 6:
        level = "Strong"
    elif score >= 4:
        level = "Medium"
    else:
        level = "Weak"

    if not feedback:
        feedback.append("Good mix of length and character types.")
    return level, feedback


def main():
    print("=" * 45)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 45)
    print("Privacy note: input is checked locally, not saved.")
    password = getpass.getpass("Enter a sample password to check: ")

    if not password:
        print("No password entered.")
        return

    strength, tips = check_password(password)
    print(f"\nStrength: {strength}")
    print("Suggestions:")
    for tip in tips:
        print(f"- {tip}")
    print("\nFor real accounts, use a unique password and a trusted password manager.")


if __name__ == "__main__":
    main()
