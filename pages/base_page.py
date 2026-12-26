from playwright.sync_api import Page
from config import BASE_URL

class BasePage:
    #base url of site
    BASE_URL = BASE_URL #comes from config, not hardcoded
    
    def __init__(self,page: Page):
        self.page = page #every page needs the browser reference
        #LogOut
        self.log_out = page.get_by_role('link', name="Log Out")

    #Common actions ALL pages can use:
    def goto(self, path: str):
        self.page.goto(self.BASE_URL+path)

    def get_title(self):
        self.page.title()

    def is_element_visible(self,locator):
        return locator.is_visible()
