import string

def check_password_strength(password):
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)

    if length < 6:
        return "Weak"
    elif length >= 6 and has_upper and has_lower:
        if length >= 8 and has_upper and has_lower and has_digit and has_special:
            return "Strong"
        else:
            return "Moderate"
    else:
        return "Weak"

def is_common_password(password):
    common_passwords = [
        "password", "123456", "123456789", "12345678", "12345", "qwerty",
        "abc123", "password123", "admin", "letmein", "welcome", "monkey",
        "dragon", "master", "hello", "login", "passw0rd", "football"
    ]
    return password.lower() in common_passwords

def has_repeated_characters(password):
    if len(password) < 3:
        return False
    for i in range(len(password) - 2):
        if password[i] == password[i+1] == password[i+2]:
            return True
    return False

def get_password_analysis(password):
    return {
        'length': len(password),
        'has_upper': any(c.isupper() for c in password),
        'has_lower': any(c.islower() for c in password),
        'has_digit': any(c.isdigit() for c in password),
        'has_special': any(c in string.punctuation for c in password),
        'strength': check_password_strength(password),
        'is_common': is_common_password(password),
        'has_repeated_chars': has_repeated_characters(password)
    }
