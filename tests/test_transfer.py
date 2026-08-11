import pytest
from playwright.sync_api import Page, expect
from pages.open_account_page import OpenAccountPage
from pages.transfer_funds_page import TransferFundsPage
from pages.login_page import LoginPage

def test_open_account_and_transfer(page: Page, register_user):
    #1. Log in as fresh user using fixture
    login_page_object = LoginPage(page)
    login_page_object.load()

    login_page_object.login(register_user["username"], register_user["password"])
    expect(login_page_object.get_accounts_heading()).to_be_visible()

    #2. Open a new savings account and get the account number
    open_account_page_object = OpenAccountPage(page)
    open_account_page_object.load()
    open_account_page_object.open_savings_account()
    expect(open_account_page_object.success_heading).to_be_visible()

    new_account_number = open_account_page_object.get_new_account_number()
    
    #3. Transfer funds in same newly opened account
    transfer_funds_page_object = TransferFundsPage(page)
    transfer_funds_page_object.load()
    transfer_funds_page_object.transfer("500",new_account_number,new_account_number)

    #4. Verify the transfer successful status
    expect(transfer_funds_page_object.success_heading).to_be_visible()