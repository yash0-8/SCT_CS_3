import re

def password_strength_checker(password):
    """
    Assesses the strength of a password based on several criteria.

    Args:
        password (str): The password to be assessed.

    Returns:
        str: A string indicating the password's strength (e.g., 'Very Strong', 'Strong', 'Moderate', 'Weak').
    """

    # --- Criteria Assessment ---
    criteria = {
        "length_met": False,
        "has_lowercase": False,
        "has_uppercase": False,
        "has_number": False,
        "has_special_char": False
    }

    # 1. Password length check
    min_length_strong = 12
    if len(password) >= min_length_strong:
        criteria["length_met"] = True

    # 2. Character type checks
    if re.search(r'[a-z]', password):
        criteria["has_lowercase"] = True
    if re.search(r'[A-Z]', password):
        criteria["has_uppercase"] = True
    if re.search(r'[0-9]', password):
        criteria["has_number"] = True
    if re.search(r'[!@#$%^&*()_+={}\[\]:;"\'<,>.?/\\|`~]', password):
        criteria["has_special_char"] = True

    # --- Scoring Logic ---
    score = 0
    if criteria["length_met"]:
        score += 3
    if criteria["has_lowercase"]:
        score += 1
    if criteria["has_uppercase"]:
        score += 1
    if criteria["has_number"]:
        score += 1
    if criteria["has_special_char"]:
        score += 2

    # --- Strength Determination ---
    if score >= 7:
        return 'Very Strong'
    elif score >= 5:
        return 'Strong'
    elif score >= 3:
        return 'Moderate'
    else:
        return 'Weak'

# --- Interactive Mode ---
if __name__ == "__main__":
    print("--- Password Strength Assessor ---")
    print("This tool will assess your password's strength. Type 'exit' to quit.")
    
    while True:
        try:
            user_password = input("Please enter a password to check: ")
            
            if user_password.lower() == 'exit':
                print("Exiting...")
                break
            
            strength = password_strength_checker(user_password)
            print(f"\nPassword Strength: {strength}\n")
            
        except Exception as e:
            print(f"An error occurred: {e}. Please try again.\n")