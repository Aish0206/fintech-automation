import time

import pytest
from playwright.sync_api import Page
from pages.register_page import RegisterPage

from config import DEFAULT_PASSWORD

@pytest.fixture(scope="function")
def register_user(page: Page):
    #Create a new user and return the login credentials.

    # Generate a unique username for each test
    username = f"user_{int(time.time())}"
    password = DEFAULT_PASSWORD

    # Open the registration page
    register_page = RegisterPage(page)
    register_page.load()

    # Register the new user
    register_page.register(
        first_name="Test",
        last_name="User",
        address="address",
        city="city",
        state="state",
        zip_code="110011",
        phone_number="98765401230",
        ssn="123-45-6789",
        username=username,
        password=password,
        confirm_password=password,
    )
    register_page.log_out.click()

    # Return credentials for use in the test
    return {
        "username": username,
        "password": password,
    }

@pytest.fixture(scope="function")
def browser_context_args(browser_context_args):
    return{
        **browser_context_args,
        "viewport":{"width":1280,"height":720}, #for consistent window size
        "ignore_https_errors":True, #ParaBank sometimes has cert quirks
    }
