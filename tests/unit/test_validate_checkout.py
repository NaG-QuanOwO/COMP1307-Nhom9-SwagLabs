from src.checkout_validator import validate_checkout_info


def test_valid_checkout_info():
    assert validate_checkout_info("Bao", "Kha", "70000") == (True, "Valid")


def test_valid_checkout_info_with_spaces():
    assert validate_checkout_info("  Bao  ", "  Kha  ", " 700000 ") == (True, "Valid")


def test_missing_first_name():
    assert validate_checkout_info("", "Kha", "70000") == (False, "Error: First Name is required")


def test_whitespace_only_first_name():
    assert validate_checkout_info("   ", "Kha", "70000") == (False, "Error: First Name is required")


def test_missing_last_name():
    assert validate_checkout_info("Bao", "", "70000") == (False, "Error: Last Name is required")


def test_missing_postal_code():
    assert validate_checkout_info("Bao", "Kha", "") == (False, "Error: Postal Code is required")


def test_all_fields_empty_priority_first_name():
    assert validate_checkout_info("", "", "") == (False, "Error: First Name is required")


def test_postal_code_too_short():
    assert validate_checkout_info("Bao", "Kha", "123") == (
        False,
        "Error: Postal Code must be between 4 and 10 characters",
    )


def test_postal_code_too_long():
    assert validate_checkout_info("Bao", "Kha", "12345678901") == (
        False,
        "Error: Postal Code must be between 4 and 10 characters",
    )


def test_invalid_input_type():
    assert validate_checkout_info(None, "Kha", "70000") == (False, "Error: Invalid input type")


def test_postal_code_min_boundary_4():
    assert validate_checkout_info("Bao", "Kha", "1234") == (True, "Valid")


def test_postal_code_max_boundary_10():
    assert validate_checkout_info("Bao", "Kha", "1234567890") == (True, "Valid")