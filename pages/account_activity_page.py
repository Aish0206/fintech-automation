from playwright.sync_api import Page
from pages.base_page import BasePage

class AccountActivityPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.transaction_table = page.locator("#transactionTable")

    def load(self, account_number: str):
        #Parabank shows one account's activity at activity.htm?id=<account>
        self.goto(f"/activity.htm?id={account_number}")

    def has_transaction_containing(self, description_text: str) -> bool:
        # True if any transaction row's description contains this text
        rows = self.transaction_table.locator(f'tbody tr:has-text("{description_text}")')
        return rows.count() > 0 

    def get_transaction_count(self)-> int:
        return self.transaction_table.locator("tbody tr").count()
    