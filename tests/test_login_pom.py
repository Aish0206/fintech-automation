from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


## Negative Scenario
def test_failed_login(page: Page):
    page.context.clear_cookies()

    login_page_object = LoginPage(page)
    login_page_object.load()

    login_page_object.login("zzz_user_bad", "bad_pass_zzz")
    expect(
        login_page_object.get_error_locator()
    ).to_be_visible()

## Positive Scenario - Updated with using fixture
def test_successful_login(page: Page,register_user):
    login_page_object = LoginPage(page)
    login_page_object.load()

    login_page_object.login(register_user["username"], register_user["password"]) #updated method to generate runtime new user

    expect(
        login_page_object.get_accounts_heading()
    ).to_be_visible()




    
