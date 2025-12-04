"""Login page object for demoblaze.com."""
from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.core.base_page import BasePage


class LoginPage(BasePage):
    """Page Object Model for demoblaze.com login modal."""
    
    # Locators
    _login_modal = (By.ID, "logInModal")
    _username_input = (By.ID, "loginusername")
    _password_input = (By.ID, "loginpassword")
    _login_button = (By.XPATH, "//button[contains(text(), 'Log in')]")
    _welcome_user = (By.ID, "nameofuser")
    
    def wait_for_modal(self):
        """Wait for the login modal to be visible."""
        self.wait.until(EC.visibility_of_element_located(self._login_modal))
        return self
    
    def enter_username(self, username: str):
        """Enter username in the login form."""
        self.type(*self._username_input, text=username)
        return self
    
    def enter_password(self, password: str):
        """Enter password in the login form."""
        self.type(*self._password_input, text=password)
        return self
    
    def click_login_button(self):
        """Click the Log in button."""
        self.click(*self._login_button)
        return self
    
    def login(self, username: str, password: str):
        """Complete login process with username and password."""
        self.wait_for_modal()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        # Wait a moment for login to process (may show alert or redirect)
        try:
            # Check if there's an alert (for invalid credentials)
            alert = self.wait.until(EC.alert_is_present())
            alert_text = alert.text
            alert.accept()
            # If alert appears, login failed
            if alert_text:
                return self
        except Exception:
            # No alert means login might be successful, wait for page to update
            pass
        return self
    
    def get_welcome_text(self) -> str:
        """Get the welcome user text after login."""
        try:
            # Wait for welcome element to appear (may take a moment after login)
            # Use a longer wait time for login to complete
            from selenium.webdriver.support.ui import WebDriverWait
            wait = WebDriverWait(self.driver, 15)
            element = wait.until(EC.presence_of_element_located(self._welcome_user))
            return element.text
        except Exception:
            return ""
    
    def is_logged_in(self, username: str) -> bool:
        """Check if user is logged in by verifying welcome message."""
        welcome_text = self.get_welcome_text()
        return f"Welcome {username}" in welcome_text
