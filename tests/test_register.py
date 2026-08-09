import time
import pytest
from playwright.sync_api import Page, expect
from pages.register_page import RegisterPage

@pytest.mark.smoke
def test_register_new_user(page: Page):
    #Verify that a new user can register successfully.

    # Create the Register Page object
    register_page = RegisterPage(page)

    # Open the registration page
    register_page.load()

    # Generate a unique username
    unique_username = f"user_{int(time.time())}"

    # Test data
    password = "Test@123"
    confirm_password = password
    first_name = "Test"
    last_name = "User"
    address = "Pune"
    city = "Pune"
    state = "MH"
    zip_code = "110111"
    phone_number = "9876540123"
    ssn = "123-45-6789"

    # Register a new user
    register_page.register(
        first_name,
        last_name,
        address,
        city,
        state,
        zip_code,
        phone_number,
        ssn,
        unique_username,
        password,
        confirm_password
    )

    # Verify successful registration
    expect(register_page.welcome_screen_title()).to_be_visible()
    expect(register_page.welcome_screen_message()).to_be_visible()

@pytest.mark.regression
def test_negative_no_details_register(page: Page):
    #Verify validation messages when all fields are left empty.

    # Create the Register Page object
    register_page = RegisterPage(page)

    # Open the registration page
    register_page.load()

    # Submit the form without entering any data
    register_page.register("", "", "", "", "", "", "", "", "", "", "")

    # Verify all mandatory field validation messages
    expect(register_page.validation_errors["first_name"]).to_be_visible()
    expect(register_page.validation_errors["last_name"]).to_be_visible()
    expect(register_page.validation_errors["address"]).to_be_visible()
    expect(register_page.validation_errors["city"]).to_be_visible()
    expect(register_page.validation_errors["state"]).to_be_visible()
    expect(register_page.validation_errors["zip_code"]).to_be_visible()
    expect(register_page.validation_errors["ssn"]).to_be_visible()
    expect(register_page.validation_errors["username"]).to_be_visible()
    expect(register_page.validation_errors["password"]).to_be_visible()
    expect(register_page.validation_errors["confirm_password"]).to_be_visible()

@pytest.mark.regression
def test_negative_only_username_password_fill(page: Page):
    #Verify validation when only username and password are provided.

    register_page = RegisterPage(page)
    register_page.load()

    # Fill only account credentials
    register_page.register(
        first_name="",
        last_name="",
        address="",
        city="",
        state="",
        zip_code="",
        phone_number="",
        ssn="",
        username="Test",
        password="pass@123",
        confirm_password="pass@123"
    )

    # Verify personal information validation messages
    expect(register_page.validation_errors["first_name"]).to_be_visible()
    expect(register_page.validation_errors["last_name"]).to_be_visible()
    expect(register_page.validation_errors["address"]).to_be_visible()
    expect(register_page.validation_errors["city"]).to_be_visible()
    expect(register_page.validation_errors["state"]).to_be_visible()
    expect(register_page.validation_errors["zip_code"]).to_be_visible()
    expect(register_page.validation_errors["ssn"]).to_be_visible()

@pytest.mark.regression
def test_negative_only_username_password_missing(page: Page):
    #Verify validation when username and password are missing.

    register_page = RegisterPage(page)
    register_page.load()

    # Fill only personal information
    register_page.register(
        first_name="Test",
        last_name="User",
        address="Pune",
        city="Pune",
        state="MH",
        zip_code="110111",
        phone_number="9876540123",
        ssn="123-45-6789",
        username="",
        password="",
        confirm_password=""
    )

    # Verify account credential validation messages
    expect(register_page.validation_errors["username"]).to_be_visible()
    expect(register_page.validation_errors["password"]).to_be_visible()
    expect(register_page.validation_errors["confirm_password"]).to_be_visible()

@pytest.mark.regression
def test_negative_confirm_password_not_match(page: Page):
    #Verify validation when password and confirm password do not match.

    register_page = RegisterPage(page)
    register_page.load()

    # Fill the registration form with mismatched passwords
    register_page.register(
        first_name="Test",
        last_name="User",
        address="Address",
        city="City",
        state="State",
        zip_code="110110",
        phone_number="9987990012",
        ssn="123-456-7890",
        username="abc",
        password="pass@123",
        confirm_password="pass@1234"
    )

    # Verify password mismatch validation message
    expect(
        register_page.validation_errors["confirm_password_not_match"]
    ).to_be_visible()