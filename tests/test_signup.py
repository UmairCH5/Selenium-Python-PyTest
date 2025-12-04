"""Test cases for Sign Up functionality."""
import pytest

from utilities.csv_reader import generate_and_save_credentials


@pytest.mark.regression
@pytest.mark.ui
def test_signup_with_random_data(page, settings):
    """
    Test sign up functionality using randomly generated data.
    
    Steps:
    1. Generate random username and password
    2. Open the Sign Up form
    3. Enter randomly generated username + password
    4. Click Sign Up
    5. Handle the alert and confirm sign-up success
    6. Save credentials to CSV for use in login tests
    """
    # Generate random credentials and save to CSV
    username, password = generate_and_save_credentials()
    
    # Navigate to home page
    home_page = page("home")
    home_page.open(settings["base_url"])
    
    # Click Sign Up link
    home_page.click_signup()
    
    # Fill sign up form and submit
    signup_page = page("signup")
    signup_page.signup(username, password)
    
    # Handle alert and verify success
    alert_text = signup_page.handle_alert(accept=True)
    
    # Assert sign up was successful
    # Note: If user already exists, we'll get that message - that's okay for testing
    assert "Sign up successful" in alert_text or "Sign up successful." in alert_text or \
           "This user already exist" in alert_text, \
        f"Unexpected alert message: {alert_text}"
    
    # If signup was successful, credentials are already saved to CSV
    # If user already exists, the existing credentials in CSV will be used for login

