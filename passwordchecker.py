import re

def check_password_strength(password):
    # Criteria
    length_error = len(password) < 8
    lowercase_error = re.search(r"[a-z]", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    digit_error = re.search(r"\d", password) is None
    special_char_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    # Feedback
    errors = []
    if length_error:
        errors.append("Password should be at least 8 characters long.")
    if lowercase_error:
        errors.append("Password should include at least one lowercase letter.")
    if uppercase_error:
        errors.append("Password should include at least one uppercase letter.")
    if digit_error:
        errors.append("Password should include at least one number.")
    if special_char_error:
        errors.append("Password should include at least one special character (!@#$%^&* etc.).")

    # Strength Rating
    score = 5 - sum([length_error, lowercase_error, uppercase_error, digit_error, special_char_error])

    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return strength, errors


if __name__ == "__main__":
    print("=== Password Complexity Checker ===")
    password = input("Enter a password to check: ")
    strength, feedback = check_password_strength(password)

    print(f"\nPassword Strength: {strength}")
    if feedback:
        print("Suggestions to improve:")
        for f in feedback:
            print(f"- {f}")
    else:
        print("Your password meets all the requirements!")
