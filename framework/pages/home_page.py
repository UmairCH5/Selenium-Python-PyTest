"""Home page object for demoblaze.com."""
from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.core.base_page import BasePage


class HomePage(BasePage):
    """Page Object Model for demoblaze.com home page."""
    
    # Locators
    _signup_link = (By.ID, "signin2")
    _login_link = (By.ID, "login2")
    _cart_link = (By.ID, "cartur")
    _welcome_user = (By.ID, "nameofuser")
    _product_card = (By.CSS_SELECTOR, "div.card.h-100")
    _product_title = (By.CSS_SELECTOR, "h4.card-title a")
    
    def open(self, base_url: str):
        """Navigate to the home page."""
        self.go_to(base_url)
        return self
    
    def click_signup(self):
        """Click on Sign Up link."""
        self.click(*self._signup_link)
        return self
    
    def click_login(self):
        """Click on Login link."""
        self.click(*self._login_link)
        return self
    
    def click_cart(self):
        """Click on Cart link."""
        self.click(*self._cart_link)
        return self
    
    def get_welcome_text(self) -> str:
        """Get the welcome user text after login."""
        try:
            element = self.wait.until(EC.presence_of_element_located(self._welcome_user))
            return element.text
        except Exception:
            return ""
    
    def click_first_product(self):
        """Click on the first product title link."""
        # Wait for products to load, then click the first product title
        self.wait.until(EC.presence_of_element_located(self._product_title))
        self.click(*self._product_title)
        return self
    
    def get_product_titles(self) -> list[str]:
        """Get all product titles on the page."""
        elements = self.driver.find_elements(*self._product_title)
        return [elem.text for elem in elements]
