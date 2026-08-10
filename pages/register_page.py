from playwright.sync_api import Page
from pages.base_page import BasePage


class RegisterPage(BasePage):
    #Page Object for the ParaBank Registration page.

    def __init__(self, page: Page):
        # Initialize the BasePage
        super().__init__(page)

        # Registration form locators
        self.first_name = page.locator('[id="customer.firstName"]')
        self.last_name = page.locator('[id="customer.lastName"]')
        self.address = page.locator('[id="customer.address.street"]')
        self.city = page.locator('[id="customer.address.city"]')
        self.state = page.locator('[id="customer.address.state"]')
        self.zip_code = page.locator('[id="customer.address.zipCode"]')
        self.phone_number = page.locator('[id="customer.phoneNumber"]')
        self.ssn = page.locator('[id="customer.ssn"]')

        # Account credentials
        self.reg_username = page.locator('[id="customer.username"]')
        self.reg_password = page.locator('[id="customer.password"]')
        self.password_confirm = page.locator('[id="repeatedPassword"]')

        # Register button
        self.register_button = page.get_by_role("button", name="Register")

        # Registration success locators
        self.reg_welcome_message_title = page.get_by_role(
            "heading", name="Welcome"
        )
        self.reg_welcome_message = page.get_by_text(
            "Your account was created successfully. You are now logged in."
        )

        #Registration failed for missing values
        self.validation_errors = {
            "first_name": page.locator('[id="customer.firstName.errors"]'),
            "last_name": page.locator('[id="customer.lastName.errors"]'),
            "address": page.locator('[id="customer.address.street.errors"]'),
            "city" : page.locator('[id="customer.address.city.errors"]'),
            "state" : page.locator ('[id="customer.address.state.errors"]'),
            "zip_code" : page.locator('[id="customer.address.zipCode.errors"]'),
            "ssn" : page.locator('[id="customer.ssn.errors"]'),
            "username" : page.locator('[id="customer.username.errors"]'),
            "password" : page.locator('[id="customer.password.errors"]'),
            "confirm_password" : page.locator('[id="repeatedPassword.errors"]'),
        
        #confirm password not match 
            "confirm_password_not_match" : page.locator('[id="repeatedPassword.errors"]')
        
        }

        #LogOut
        self.log_out = page.get_by_role('link', name="Log Out")


    def load(self):
        #Open the registration page.
        self.goto("/register.htm")

    def register(
    self,
    first_name: str,
    last_name: str,
    address: str,
    city: str,
    state: str,
    zip_code: str,
    phone_number: str,
    ssn: str,
    username: str,
    password: str,
    confirm_password: str):
    
        #Register a new user.

        # Fill personal details
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.address.fill(address)
        self.city.fill(city)
        self.state.fill(state)
        self.zip_code.fill(zip_code)
        self.phone_number.fill(phone_number)
        self.ssn.fill(ssn)

        # Fill account credentials
        self.reg_username.fill(username)
        self.reg_password.fill(password)
        self.password_confirm.fill(confirm_password)

        # Submit the registration form
        self.register_button.click()

    def welcome_screen_title(self):
        #Return the Welcome heading locator.
        return self.reg_welcome_message_title

    def welcome_screen_message(self):
        #Return the registration success message locator.
        return self.reg_welcome_message