"""Sign Up page object for demoblaze.com."""
from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.core.base_page import BasePage


class SignUpPage(BasePage):
    """Page Object Model for demoblaze.com sign up modal."""
    
    # Locators
    _signup_modal = (By.ID, "signInModal")
    _username_input = (By.ID, "sign-username")
    _password_input = (By.ID, "sign-password")
    _signup_button = (By.XPATH, "//button[contains(text(), 'Sign up')]")
    _close_button = (By.XPATH, "//div[@id='signInModal']//button[contains(text(), 'Close')]")
    
    def wait_for_modal(self):
        """Wait for the sign up modal to be visible."""
        self.wait.until(EC.visibility_of_element_located(self._signup_modal))
        return self
    
    def enter_username(self, username: str):
        """Enter username in the sign up form."""
        self.type(*self._username_input, text=username)
        return self
    
    def enter_password(self, password: str):
        """Enter password in the sign up form."""
        self.type(*self._password_input, text=password)
        return self
    
    def click_signup_button(self):
        """Click the Sign up button."""
        self.click(*self._signup_button)
        return self
    
    def signup(self, username: str, password: str):
        """Complete sign up process with username and password."""
        self.wait_for_modal()
        self.enter_username(username)
        self.enter_password(password)
        self.click_signup_button()
        return self
    
    def handle_alert(self, accept: bool = True) -> str:
        """
        Handle alert dialog.
        
        Args:
            accept: True to accept alert, False to dismiss
            
        Returns:
            Alert text message
        """
        alert = self.wait.until(EC.alert_is_present())
        alert_text = alert.text
        if accept:
            alert.accept()
        else:
            alert.dismiss()
        return alert_text

