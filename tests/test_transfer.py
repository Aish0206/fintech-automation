from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.open_account_page import OpenAccountPage
from pages.transfer_funds_page import TransferFundsPage
from pages.accounts_overview_page import AccoutsOverviewPage

def test_trasfer_moves_money(page: Page, register_user):
    #1. Login as fresh user
    login = LoginPage(page)
    login.load()
    login.login(register_user["username"], register_user['password'])

    #2. Open a second account, capture its number
    open_acc = OpenAccountPage(page)
    open_acc.load()
    open_acc.open_savings_account()
    expect(open_acc.success_heading).to_be_visible()
    new_account = open_acc.get_new_account_number()

    #3. Go to overview, find the two account numbers
    overview = AccoutsOverviewPage(page)
    overview.load()
    all_accounts = overview.get_account_numbers()
    #the account that is NOT the new one is the original
    original_account = [a for a in all_accounts if a!= new_account][0]

    #4. Read balances BEFORE the transfer
    from_before = overview.get_balance(original_account)
    to_before = overview.get_balance(new_account)

    #5. Transfer a known amount from original -> new
    amount = 100.0
    transfer = TransferFundsPage(page)
    transfer.load()
    transfer.transfer(str(int(amount)), original_account, new_account)
    expect(transfer.success_heading).to_be_visible()

    #6. Read balances AFTER
    overview.load()
    from_after = overview.get_balance(original_account)
    to_after = overview.get_balance(new_account)

    #7. THE REAL ASSERTIONS: money actually moved
    assert from_after == from_before - amount, "Source account did not decrease correctly"
    assert to_after == to_before + amount, "Destination account did not increase correctly"