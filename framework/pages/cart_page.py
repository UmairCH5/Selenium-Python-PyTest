"""Cart page object for demoblaze.com."""
from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.core.base_page import BasePage


class CartPage(BasePage):
    """Page Object Model for demoblaze.com cart page."""
    
    # Locators
    _cart_table = (By.ID, "tbodyid")
    _cart_items = (By.CSS_SELECTOR, "tbody#tbodyid tr")
    _product_name_in_cart = (By.CSS_SELECTOR, "td:nth-child(2)")
    _delete_link = (By.XPATH, "//a[contains(text(), 'Delete')]")
    _place_order_button = (By.XPATH, "//button[contains(text(), 'Place Order')]")
    
    def get_cart_items_count(self) -> int:
        """Get the number of items in the cart."""
        try:
            items = self.wait.until(EC.presence_of_all_elements_located(self._cart_items))
            return len(items)
        except Exception:
            return 0
    
    def get_product_names_in_cart(self) -> list[str]:
        """Get list of product names in the cart."""
        try:
            items = self.wait.until(EC.presence_of_all_elements_located(self._cart_items))
            product_names = []
            for item in items:
                name_elem = item.find_element(*self._product_name_in_cart)
                product_names.append(name_elem.text)
            return product_names
        except Exception:
            return []
    
    def is_product_in_cart(self, product_name: str) -> bool:
        """Check if a product is present in the cart."""
        product_names = self.get_product_names_in_cart()
        return product_name in product_names
    
    def click_delete_for_first_item(self):
        """Click Delete link for the first item in cart."""
        try:
            items = self.wait.until(EC.presence_of_all_elements_located(self._cart_items))
            if items:
                initial_count = len(items)
                delete_link = items[0].find_element(*self._delete_link)
                delete_link.click()
                # Wait for the item count to decrease or cart to become empty
                self.wait.until(
                    lambda d: len(d.find_elements(*self._cart_items)) < initial_count or 
                             len(d.find_elements(*self._cart_items)) == 0
                )
        except Exception:
            pass
        return self
    
    def is_cart_empty(self) -> bool:
        """Check if the cart is empty."""
        return self.get_cart_items_count() == 0
    
    def click_place_order(self):
        """Click Place Order button."""
        self.click(*self._place_order_button)
        return self

