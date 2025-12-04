"""Product page object for demoblaze.com."""
from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.core.base_page import BasePage


class ProductPage(BasePage):
    """Page Object Model for demoblaze.com product details page."""
    
    # Locators
    _product_name = (By.CSS_SELECTOR, "h2.name")
    _product_price = (By.CSS_SELECTOR, "h3.price-container")
    _add_to_cart_button = (By.XPATH, "//a[contains(text(), 'Add to cart')]")
    
    def get_product_name(self) -> str:
        """Get the product name."""
        return self.text_of(*self._product_name)
    
    def get_product_price(self) -> str:
        """Get the product price."""
        return self.text_of(*self._product_price)
    
    def click_add_to_cart(self):
        """Click Add to cart button."""
        self.click(*self._add_to_cart_button)
        return self
    
    def add_to_cart_and_handle_alert(self) -> str:
        """
        Add product to cart and handle the alert.
        
        Returns:
            Alert text message
        """
        self.click_add_to_cart()
        alert = self.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        return alert_text

