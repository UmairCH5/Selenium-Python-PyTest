"""Checkout page object for demoblaze.com."""
from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.core.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object Model for demoblaze.com checkout/place order modal."""
    
    # Locators
    _order_modal = (By.ID, "orderModal")
    _name_input = (By.ID, "name")
    _country_input = (By.ID, "country")
    _city_input = (By.ID, "city")
    _credit_card_input = (By.ID, "card")
    _month_input = (By.ID, "month")
    _year_input = (By.ID, "year")
    _purchase_button = (By.XPATH, "//button[contains(text(), 'Purchase')]")
    _close_button = (By.XPATH, "//div[@id='orderModal']//button[contains(text(), 'Close')]")
    _success_message = (By.XPATH, "//div[contains(@class, 'sweet-alert')]//h2")
    _success_details = (By.XPATH, "//div[contains(@class, 'sweet-alert')]//p")
    _ok_button = (By.XPATH, "//button[contains(@class, 'confirm')]")
    
    def wait_for_modal(self):
        """Wait for the place order modal to be visible."""
        self.wait.until(EC.visibility_of_element_located(self._order_modal))
        return self
    
    def enter_name(self, name: str):
        """Enter name in the checkout form."""
        self.type(*self._name_input, text=name)
        return self
    
    def enter_country(self, country: str):
        """Enter country in the checkout form."""
        self.type(*self._country_input, text=country)
        return self
    
    def enter_city(self, city: str):
        """Enter city in the checkout form."""
        self.type(*self._city_input, text=city)
        return self
    
    def enter_credit_card(self, card: str):
        """Enter credit card number in the checkout form."""
        self.type(*self._credit_card_input, text=card)
        return self
    
    def enter_month(self, month: str):
        """Enter month in the checkout form."""
        self.type(*self._month_input, text=month)
        return self
    
    def enter_year(self, year: str):
        """Enter year in the checkout form."""
        self.type(*self._year_input, text=year)
        return self
    
    def click_purchase(self):
        """Click the Purchase button."""
        self.click(*self._purchase_button)
        return self
    
    def fill_checkout_form(self, name: str, country: str, city: str, 
                          credit_card: str, month: str, year: str):
        """Fill the complete checkout form."""
        self.enter_name(name)
        self.enter_country(country)
        self.enter_city(city)
        self.enter_credit_card(credit_card)
        self.enter_month(month)
        self.enter_year(year)
        return self
    
    def complete_purchase(self, name: str, country: str, city: str,
                         credit_card: str, month: str, year: str) -> tuple[str, str]:
        """
        Complete the purchase process.
        
        Returns:
            Tuple of (success_message, success_details)
        """
        self.wait_for_modal()
        self.fill_checkout_form(name, country, city, credit_card, month, year)
        self.click_purchase()
        
        # Wait for success message
        success_msg = self.wait.until(EC.presence_of_element_located(self._success_message))
        success_text = success_msg.text
        
        # Get success details
        try:
            details_elem = self.driver.find_element(*self._success_details)
            details_text = details_elem.text
        except Exception:
            details_text = ""
        
        # Click OK button to close the success dialog
        try:
            ok_btn = self.wait.until(EC.element_to_be_clickable(self._ok_button))
            ok_btn.click()
        except Exception:
            pass
        
        return success_text, details_text

