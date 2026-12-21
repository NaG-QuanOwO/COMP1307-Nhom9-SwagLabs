def validate_checkout_info(first, last, postal):
    if not isinstance(first, str) or not isinstance(last, str) or not isinstance(postal, str):
        return False, "Error: Invalid input type"

    first_clean = first.strip()
    last_clean = last.strip()
    postal_clean = postal.strip()

    if not first_clean:
        return False, "Error: First Name is required"

    if not last_clean:
        return False, "Error: Last Name is required"

    if not postal_clean:
        return False, "Error: Postal Code is required"

    if len(postal_clean) < 4 or len(postal_clean) > 10:
        return False, "Error: Postal Code must be between 4 and 10 characters"

    return True, "Valid"