from playwright.sync_api import Page
from pages.base_page import BasePage


class TransferFundsPage(BasePage):
    #Page Object for the Transfer Funds page.

    def __init__(self, page: Page):
        super().__init__(page)

        # Transfer form locators
        self.amount_input = page.locator("#amount")
        self.from_account_dropdown = page.locator("#fromAccountId")
        self.to_account_dropdown = page.locator("#toAccountId")
        self.transfer_button = page.get_by_role("button", name="Transfer")

        # Transfer result locator
        self.success_heading = page.get_by_role("heading", name="Transfer Complete!")

    def load(self):
        #Open the transfer funds page.
        self.goto("/transfer.htm")

    def transfer(self,amount: str,from_account: str,to_account: str): #Transfer funds between two accounts.
        
        # Enter transfer amount
        self.amount_input.fill(amount)

        # Select source and destination accounts
        self.from_account_dropdown.select_option(from_account)
        self.to_account_dropdown.select_option(to_account)

        # Submit the transfer
        self.transfer_button.click()