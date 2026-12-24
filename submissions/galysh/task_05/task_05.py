def check_password(password):
    if not isinstance(password, str):
        raise TypeError("Нужно передать строку")
    errors = []
    if len(password) < 8:
        errors.append("too_short")
    if not any(c.isdigit() for c in password):
        errors.append("no_digit")
    if not any(c.isupper() for c in password):
        errors.append("no_upper")
    if not any(c.islower() for c in password):
        errors.append("no_lower")
    return errors