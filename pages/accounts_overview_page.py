from playwright.sync_api import Page
from pages.base_page import BasePage

class AccountsOverviewPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.accounts_heading = page.get_by_role('heading',name="Accounts Overview")

    def load(self):
        self.goto("/overview.htm")

    def get_balance(self,account_number: str) -> float:
        #In the overview table, each row has the account number as a link,
        #and the balance in a cell in the same row.
        row = self.page.locator(f'tr:has(a:text-is("{account_number}"))')
        balance_text = row.locator("td").nth(1).inner_text() #2nd cell = balance

        #balance looks like "$500.00" --> strip $ and commas, convert to float 
        return float(balance_text.replace("$","").replace(",",""))

    def get_account_numbers(self) -> list:
        #all account-number links in the overview table
        return self.page.locator('table#accountTable a').all_inner_texts()