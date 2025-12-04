"""Test cases for Login functionality."""
import pytest

from utilities.csv_reader import get_user_credentials


@pytest.mark.regression
@pytest.mark.ui
def test_login_with_stored_credentials(page, settings):
    """
    Test login functionality using credentials stored from signup test.
    
    Steps:
    1. Read username and password from CSV (stored by signup test)
    2. Open Login form
    3. Enter username + password from CSV
    4. Click Login
    5. Confirm login success by checking "Welcome {username}" appears
    """
    # Read credentials from CSV (should be stored by signup test)
    username, password = get_user_credentials()
    
    # Navigate to home page
    home_page = page("home")
    home_page.open(settings["base_url"])
    
    # Click Login link
    home_page.click_login()
    
    # Fill login form and submit
    login_page = page("login")
    login_page.login(username, password)
    
    # Handle alert if present (for invalid credentials)
    try:
        from selenium.webdriver.support import expected_conditions as EC
        alert = login_page.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        # If alert appears, login failed
        assert False, f"Login failed with alert: {alert_text}"
    except Exception:
        # No alert means login might be successful, continue
        pass
    
    # Verify login success by checking welcome message
    welcome_text = login_page.get_welcome_text()
    assert f"Welcome {username}" in welcome_text, \
        f"Expected 'Welcome {username}' but got: {welcome_text}"
    
    # Alternative verification using is_logged_in method
    assert login_page.is_logged_in(username), \
        f"User {username} is not logged in successfully"

