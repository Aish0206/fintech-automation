from playwright.sync_api import Page
from pages.base_page import BasePage

class OpenAccountPage(BasePage):
    #Page Object for the Open Account page.

    def __init__(self, page: Page):
        super().__init__(page)

        self.account_type_dropdown = page.locator("#type")
        self.from_account_dropdown = page.locator('#fromAccountId')
        self.open_account_button = page.get_by_role('button', name='Open New Account')

        self.success_heading = page.get_by_role('heading',name="Account Opened!")
        self.new_account_id = page.locator('#newAccountId')# the new account number link

    def load(self):
        #Open the open account page.
        self.goto("/openaccount.htm")

    def open_savings_account(self):
        #select "SAVINGS" from the dropdown of account type, then click on Open New Account button
        self.account_type_dropdown.select_option("SAVINGS")
        #self.from_account_dropdown.select_option()
        self.open_account_button.click()

    def existing_account(self):
        return self.from_account_dropdown.inner_text()
    
    def get_new_account_number(self):
        #return the newly created account number
        return self.new_account_id.inner_text()         