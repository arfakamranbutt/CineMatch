def validate_signup(username, password, existing_users):
    if not username or not password:
        return False, "Username and password are required."
    if username in existing_users:
        return False, "That username is already taken."
    if len(password) < 4:
        return False, "Password must be at least 4 characters."
    return True, ""


def validate_login(username, password, existing_users):
    if not username or not password:
        return False, "Username and password are required."
    if username not in existing_users:
        return False, "No account with that username."
    return True, ""
