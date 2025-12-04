"""Negative test cases for Login functionality."""
import pytest

from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.regression
@pytest.mark.ui
def test_login_with_invalid_username(page, settings):
    """
    Test login with invalid username.
    
    Steps:
    1. Open Login form
    2. Enter invalid username and valid password
    3. Click Login
    4. Verify login fails (alert should appear or user not logged in)
    """
    # Navigate to home page
    home_page = page("home")
    home_page.open(settings["base_url"])
    home_page.click_login()
    
    # Fill login form with invalid username
    login_page = page("login")
    login_page.login("invalid_user_12345", "Test123")
    
    # Wait for alert and verify error message
    try:
        alert = login_page.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        
        # Verify error message
        assert "User does not exist" in alert_text or \
               "Wrong password" in alert_text or \
               "Please fill out Username and Password" in alert_text, \
            f"Expected error message, but got: {alert_text}"
    except Exception:
        # If no alert, verify user is not logged in
        welcome_text = login_page.get_welcome_text()
        assert not welcome_text or "Welcome" not in welcome_text, \
            "User should not be logged in with invalid credentials"


@pytest.mark.regression
@pytest.mark.ui
def test_login_with_invalid_password(page, settings):
    """
    Test login with invalid password.
    
    Steps:
    1. Open Login form
    2. Enter valid username and invalid password
    3. Click Login
    4. Verify login fails
    """
    # Navigate to home page
    home_page = page("home")
    home_page.open(settings["base_url"])
    home_page.click_login()
    
    # Fill login form with invalid password
    login_page = page("login")
    login_page.login("Usertest", "WrongPassword123")
    
    # Wait for alert and verify error message
    try:
        alert = login_page.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        
        # Verify error message
        assert "Wrong password" in alert_text or \
               "User does not exist" in alert_text or \
               "Please fill out Username and Password" in alert_text, \
            f"Expected error message, but got: {alert_text}"
    except Exception:
        # If no alert, verify user is not logged in
        welcome_text = login_page.get_welcome_text()
        assert not welcome_text or "Welcome" not in welcome_text, \
            "User should not be logged in with invalid password"


@pytest.mark.regression
@pytest.mark.ui
def test_login_with_empty_username(page, settings):
    """
    Test login with empty username.
    
    Steps:
    1. Open Login form
    2. Leave username empty, enter password
    3. Click Login
    4. Verify login fails
    """
    # Navigate to home page
    home_page = page("home")
    home_page.open(settings["base_url"])
    home_page.click_login()
    
    # Fill login form with empty username
    login_page = page("login")
    login_page.wait_for_modal()
    login_page.enter_password("Test123")
    login_page.click_login_button()
    
    # Wait for alert and verify error message
    try:
        alert = login_page.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        
        # Verify error message
        assert "Please fill out Username and Password" in alert_text or \
               "Please fill out" in alert_text, \
            f"Expected validation error message, but got: {alert_text}"
    except Exception:
        # If no alert, verify user is not logged in
        welcome_text = login_page.get_welcome_text()
        assert not welcome_text or "Welcome" not in welcome_text, \
            "User should not be logged in with empty username"


@pytest.mark.regression
@pytest.mark.ui
def test_login_with_empty_password(page, settings):
    """
    Test login with empty password.
    
    Steps:
    1. Open Login form
    2. Enter username, leave password empty
    3. Click Login
    4. Verify login fails
    """
    # Navigate to home page
    home_page = page("home")
    home_page.open(settings["base_url"])
    home_page.click_login()
    
    # Fill login form with empty password
    login_page = page("login")
    login_page.wait_for_modal()
    login_page.enter_username("Usertest")
    login_page.click_login_button()
    
    # Wait for alert and verify error message
    try:
        alert = login_page.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        
        # Verify error message
        assert "Please fill out Username and Password" in alert_text or \
               "Please fill out" in alert_text, \
            f"Expected validation error message, but got: {alert_text}"
    except Exception:
        # If no alert, verify user is not logged in
        welcome_text = login_page.get_welcome_text()
        assert not welcome_text or "Welcome" not in welcome_text, \
            "User should not be logged in with empty password"


@pytest.mark.regression
@pytest.mark.ui
def test_login_with_empty_credentials(page, settings):
    """
    Test login with both username and password empty.
    
    Steps:
    1. Open Login form
    2. Leave both username and password empty
    3. Click Login
    4. Verify login fails
    """
    # Navigate to home page
    home_page = page("home")
    home_page.open(settings["base_url"])
    home_page.click_login()
    
    # Try to login with empty credentials
    login_page = page("login")
    login_page.wait_for_modal()
    login_page.click_login_button()
    
    # Wait for alert and verify error message
    try:
        alert = login_page.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        
        # Verify error message
        assert "Please fill out Username and Password" in alert_text or \
               "Please fill out" in alert_text, \
            f"Expected validation error message, but got: {alert_text}"
    except Exception:
        # If no alert, verify user is not logged in
        welcome_text = login_page.get_welcome_text()
        assert not welcome_text or "Welcome" not in welcome_text, \
            "User should not be logged in with empty credentials"


@pytest.mark.regression
@pytest.mark.ui
def test_login_with_special_characters(page, settings):
    """
    Test login with special characters in username.
    
    Steps:
    1. Open Login form
    2. Enter username with special characters
    3. Click Login
    4. Verify login fails
    """
    # Navigate to home page
    home_page = page("home")
    home_page.open(settings["base_url"])
    home_page.click_login()
    
    # Fill login form with special characters
    login_page = page("login")
    login_page.login("user@#$%^&*()", "Test123")
    
    # Wait for alert and verify error message
    try:
        alert = login_page.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        
        # Verify error message
        assert "User does not exist" in alert_text or \
               "Wrong password" in alert_text, \
            f"Expected error message, but got: {alert_text}"
    except Exception:
        # If no alert, verify user is not logged in
        welcome_text = login_page.get_welcome_text()
        assert not welcome_text or "Welcome" not in welcome_text, \
            "User should not be logged in with special characters in username"

