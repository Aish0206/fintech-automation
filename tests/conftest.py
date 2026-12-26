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
############# Below code is for practice purpose only #############

from practice.account import Account, SavingsAccount, CurrentsAccount #this required only for practice purpose only

@pytest.fixture(scope="function")
def normal_account():
    print ("\t --> In Function Scope - Fixture!!!")
    return Account("A", 1000)

@pytest.fixture(scope="class")
def saving_account():
    print("\t --> In Class Scope - Fixture!!!")
    yield SavingsAccount("A",1000,5)

@pytest.fixture(scope="module")
def current_accout():
    print("\t --> In Module Scope - Fixture!!!")
    yield CurrentsAccount("A",1000,1000)
    print("\nTEARDOWN: cleaning up")

